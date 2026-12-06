"""Agent-facing single-field outputs and reply continuation."""
import json
import subprocess
import sys
import unittest

import test_workflow_engine
from json_store import atomic_write, read
from output_projection import agent_output, DONE, NEXT, REPLY_NEXT


class AgentOutputTests(unittest.TestCase):
    def setUp(self):
        self.f = test_workflow_engine.EngineTests()
        self.f.setUp()
        self.addCleanup(self.f.doCleanups)
        self.catalog = read(test_workflow_engine.STUDIO / "Tools/Core/tool_catalog.json")

    def call(self, operation, **data):
        data = {"requestId": self.f.request, **data}
        raw = self.f.engine.run(operation, data)
        rendered = agent_output(operation, data, raw)
        self.assertEqual(set(rendered), {"NextAction"})
        self.assertIsInstance(rendered["NextAction"], str)
        self.assertTrue(rendered["NextAction"])
        return raw, rendered["NextAction"]

    def action(self, **data):
        return self.call("get_next_action", hostFreeSlots=3, **data)

    def native_setup(self):
        path = self.f.store.root / "Setup.json"
        setup = read(path)
        setup["hostCapabilities"]["host"] = "Codex CLI"
        setup["codexEventWake"] = {
            "schemaVersion": 1, "state": "verified", "mode": "native",
            "hostVersion": "test", "configScope": "user",
            "evidence": {"wakeOnAgentMessages": True},
        }
        atomic_write(path, setup)

    def message(self, assignment, content):
        raw, action = self.call("create_message", assignmentId=assignment,
                                messageType="QUESTION", content=content, blocking=True)
        self.assertIn(raw["message"], action)
        return raw["message"].split(" | ", 1)[1]

    def reply(self, original, answer, intake=False, **decisions):
        if intake:
            _, action = self.call("record_intake", answerAwaitingDelivery={
                "messageId": original, "content": answer}, **decisions)
            self.assertIn(self.catalog["get_reply_message"]["guide"], action)
            self.assertIn(original, action)
            self.assertIn(answer, action)
        raw, action = self.call("get_reply_message", messageId=original, content=answer)
        rid = raw["message"].split(" | ", 1)[1]
        self.assertIn(raw["message"], action)
        self.assertIn(raw["recipient"], action)
        self.assertIn(self.catalog["get_message"]["guide"], action)
        self.assertIn("deliveredReplyId: " + rid, action)
        self.assertIn("After verified delivery", action)
        _, action = self.call("get_message", messageId=original, handled=True,
                              deliveredReplyId=rid)
        self.assertEqual(action, REPLY_NEXT)
        self.assertEqual(read(self.f.store.message(self.f.request, original))["state"], "handled")
        return rid

    def test_pm_reply_continuation_and_sequential_workers(self):
        self.native_setup()
        _, action = self.call("start_request", request="GD then Engineer then QA",
                              projectRoot=str(self.f.project))
        self.assertEqual(action, NEXT)
        raw, action = self.action()
        self.assertEqual(raw["dispatch"], ["PM-INITIAL"])
        self.assertEqual(action, 'Execute Tools/ActionGuide/Orchestrator/Dispatch.md for assignment IDs: PM-INITIAL.')
        self.assertNotIn("afterBatch", raw)
        raw, action = self.call("get_spawn_sub_agent_message", assignmentId="PM-INITIAL")
        self.assertIn("Model: test-model\nReasoning effort: medium\nFresh context: true", action)
        self.assertIn("Name: " + raw["name"], action)
        self.assertIn("Message to subagent (send verbatim):\n" + raw["message"], action)
        self.assertNotIn('{"name":', action)
        self.assertNotIn("spawn_sub_agent.md", action)
        self.assertIn(str(test_workflow_engine.STUDIO / "Workflows/AllWorker/Worker-Communication.md"), action)
        self.assertIn(self.catalog["register_agent"]["guide"], action)
        _, action = self.call("register_agent", assignmentId="PM-INITIAL", workerId="pm")
        self.assertEqual(action, DONE)
        raw, action = self.action(hostActiveWorkerIds=["pm"])
        self.assertEqual(raw["action"], "END_TURN")
        self.assertEqual(action, "Execute Tools/ActionGuide/Orchestrator/EndTurn.md.")
        _, action = self.call("get_assignment", assignmentId="PM-INITIAL")
        self.assertIn("Intake.md", action)
        self.assertIn("GD then Engineer then QA", action)
        self.assertNotIn("recordPath:", action)

        owner = self.message("PM-INITIAL", "Confirm scope")
        raw, action = self.action()
        self.assertEqual(raw["messageIds"], [owner])
        self.assertIn(owner, action)
        self.call("record_intake", outstandingQuestion={"messageId": owner, "content": "Confirm scope"})
        rid = self.reply(owner, "Yes", intake=True, confirmed=True)
        intake = read(self.f.store.intake(self.f.request))
        self.assertIsNone(intake["outstandingQuestion"])
        self.assertIsNone(intake["answerAwaitingDelivery"])
        self.assertTrue(intake["confirmed"])
        raw, action = self.action()
        self.assertEqual(raw["action"], "END_TURN")
        self.assertEqual(action, "Execute Tools/ActionGuide/Orchestrator/EndTurn.md.")
        _, action = self.call("get_message", messageId=rid)
        self.assertIn("apply the reply below", action)
        self.call("get_message", messageId=rid, handled=True)

        internal = self.message("PM-INITIAL", "Approve testing and tickets")
        rid = self.reply(internal, "Approved", intake=True, testingSeams="Approved",
                         ticketBreakdown="Approved")
        self.assertEqual(self.action()[0]["action"], "END_TURN")
        self.call("get_message", messageId=rid, handled=True)
        _, action = self.call("submit_work_plan", specPath="Spec.md", handoffPath="Handoff.md",
                              disciplineAssessment={"gd":"required", "engineering":"required", "qa":"required"},
                              tickets=[{"id":"T1", "title":"Sequential test", "accountableRole":"engineering",
                                        "criteria":["Wait and return success"], "documentPath":"T1.md",
                                        "assignments":[{"id":"GD1","role":"gd","task":"Wait"},
                                                       {"id":"E1","role":"engineering","task":"Wait"},
                                                       {"id":"Q1","role":"qa","task":"Verify"}]}])
        self.assertIn("PLAN_SUBMITTED", action)
        self.assertIn("ticketRecords:\n  T1:", action)
        self.assertNotIn('{"recordPath":', action)
        self.assertEqual(self.action()[0]["action"], "ACCEPT_PLAN")
        self.assertEqual(self.call("accept_work_plan")[1], NEXT)
        for aid in ("GD1", "E1", "Q1"):
            raw, action = self.action()
            self.assertEqual(raw["dispatch"], [aid])
            self.assertEqual(action, 'Execute Tools/ActionGuide/Orchestrator/Dispatch.md for assignment IDs: ' + aid + '.')
            self.f.dispatch(aid)
            raw, action = self.action(hostActiveWorkerIds=["worker-" + aid])
            self.assertEqual(raw["action"], "END_TURN")
            self.assertEqual(action, "Execute Tools/ActionGuide/Orchestrator/EndTurn.md.")
            if aid == "Q1":
                _, action = self.call("submit_review", assignmentId=aid, verdict="PASS",
                                      findings=["Success"], evidence=["test"], candidateRevision="test")
                self.assertIn("REVIEW_PASS", action)
            else:
                _, action = self.call("submit_result", assignmentId=aid, result={"summary":"Success"})
                self.assertIn("ASSIGNMENT_COMPLETED", action)
        self.assertEqual(self.action()[0]["action"], "ACCEPT_TICKET")
        self.assertEqual(self.call("accept_ticket", ticketId="T1", evidence="PASS")[1], NEXT)
        self.assertEqual(self.action()[0]["action"], "MERGE")
        self.assertIn("Complete.md", self.call("record_merge", evidence={"nonGit":True})[1])
        _, action = self.call("build_final_report")
        self.assertIn("Success", action)
        self.assertIn("verdict: PASS", action)
        self.assertIn("tickets:", action)
        self.assertIn("recordPath:", action)
        self.assertNotIn('{"requestId":', action)

    def test_dispatch_replans_when_worker_sends_message_during_registration(self):
        self.native_setup()
        self.f.start()
        self.assertEqual(self.action()[0]["dispatch"], ["PM-INITIAL"])
        self.call("get_spawn_sub_agent_message", assignmentId="PM-INITIAL")
        mid = self.message("PM-INITIAL", "Question before registration")
        self.call("register_agent", assignmentId="PM-INITIAL", workerId="pm")
        raw, action = self.action(hostActiveWorkerIds=["pm"], eventMessageIds=[mid])
        self.assertEqual(raw["action"], "HANDLE_EVENT")
        self.assertIn(mid, action)

    def test_dispatch_replans_when_worker_completes_before_registration(self):
        self.native_setup()
        self.f.plan()
        self.assertEqual(self.action()[0]["dispatch"], ["E1"])
        self.call("get_spawn_sub_agent_message", assignmentId="E1")
        self.call("submit_result", assignmentId="E1", result={"summary": "Finished immediately"})
        self.call("register_agent", assignmentId="E1", workerId="engineer")
        raw, action = self.action()
        self.assertEqual(raw["dispatch"], ["Q1"])
        self.assertEqual(action, 'Execute Tools/ActionGuide/Orchestrator/Dispatch.md for assignment IDs: Q1.')

    def test_reply_completion_preserves_unrelated_question(self):
        self.native_setup()
        self.f.start()
        self.f.dispatch("PM-INITIAL")
        owner = self.message("PM-INITIAL", "Owner question")
        other = self.message("PM-INITIAL", "Internal question")
        question = {"messageId": owner, "content": "Owner question"}
        self.call("record_intake", outstandingQuestion=question)
        self.reply(other, "Internal answer", intake=True)
        saved = read(self.f.store.intake(self.f.request))
        self.assertEqual(saved["outstandingQuestion"], question)
        self.assertIsNone(saved["answerAwaitingDelivery"])
        self.assertEqual(self.action()[0]["messageIds"], [owner])
        self.assertEqual(self.action(deferredOwnerMessageIds=[owner])[0]["action"], "END_TURN")

    def test_wrong_delivery_id_does_not_mark_original_handled(self):
        self.f.start()
        self.f.dispatch("PM-INITIAL")
        first = self.message("PM-INITIAL", "First")
        second = self.message("PM-INITIAL", "Second")
        reply, _ = self.call("get_reply_message", messageId=second, content="Answer")
        rid = reply["message"].split(" | ", 1)[1]
        with self.assertRaises(ValueError):
            self.call("get_message", messageId=first, handled=True, deliveredReplyId=rid)
        self.assertEqual(read(self.f.store.message(self.f.request, first))["state"], "pending")

    def test_readable_outputs_preserve_needed_values(self):
        self.native_setup()
        self.f.start()
        self.f.dispatch("PM-INITIAL")
        question = "First line\nSecond line with \"quotes\" and C:\\Game"
        mid = self.message("PM-INITIAL", question)
        _, action = self.call("get_message", messageId=mid)
        self.assertIn("content:\n  First line\n  Second line with \"quotes\" and C:\\Game", action)
        self.assertIn("blocking: true", action)
        self.assertNotIn('{"senderAssignmentId":', action)
        _, action = self.call("record_intake", answerAwaitingDelivery={
            "messageId": mid, "content": question})
        self.assertIn("messageId: " + mid, action)
        self.assertIn("content:\n  First line\n  Second line", action)
        raw, action = self.call("get_reply_message", messageId=mid, content=question)
        self.assertIn(raw["message"], action)
        self.assertIn("handled: true", action)
        self.assertNotIn('{"requestId":', action)
        _, action = self.call("get_assignment", assignmentId="PM-INITIAL")
        self.assertIn("task: Perform PM intake", action)
        self.assertNotIn('{"assignment":', action)
        _, action = self.call("get_status")
        self.assertIn("requestId: " + self.f.request, action)
        self.assertIn("workerId: worker-PM-INITIAL", action)
        _, action = self.call("get_assignment_recovery", assignmentId="PM-INITIAL")
        self.assertIn("workerId: worker-PM-INITIAL", action)
        self.call("save_checkpoint", assignmentId="PM-INITIAL",
                  checkpoint={"nextAction": "Resume confirmed work"})
        _, action = self.call("get_assignment", assignmentId="PM-INITIAL")
        self.assertTrue(action.startswith("Use the saved checkpoint before executing the assignment."))
        self.assertIn("nextAction: Resume confirmed work", action)
        _, action = self.call("list_locks")
        self.assertTrue(action.endswith("(empty)"))

    def test_cli_success_and_error_are_single_field(self):
        script = test_workflow_engine.STUDIO / self.catalog["get_status"]["script"]
        result = subprocess.run([sys.executable, "-B", str(script), "--document-root", str(self.f.root)],
                                input=b"{}", capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(set(json.loads(result.stdout)), {"NextAction"})
        result = subprocess.run([sys.executable, "-B", str(script)], input=b"{}", capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(set(json.loads(result.stdout)), {"NextAction"})
        self.assertIn("--document-root", json.loads(result.stdout)["NextAction"])


if __name__ == "__main__":
    unittest.main()
