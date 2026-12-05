"""Regression coverage for agent-facing output contracts."""
import unittest

import test_workflow_engine
from output_projection import public_output


class OutputTests(unittest.TestCase):
    def setUp(self):
        self.fixture = test_workflow_engine.EngineTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)

    def call(self, action, **data):
        return self.fixture.call(action, **data)

    def test_action_specific_outputs(self):
        f = self.fixture
        f.plan(second=True)
        self.assertEqual(f.action(), {"status": "ok", "action": "DISPATCH", "guidePath": "Tools/ActionGuide/Orchestrator/Dispatch.md",
                                     "dispatch": ["E1"], "afterBatch": "WAIT",
                                     "afterBatchGuidePath": "Tools/ActionGuide/Orchestrator/Wait.md"})
        f.dispatch("E1")
        self.assertEqual(f.action(), {"status": "ok", "action": "WAIT", "guidePath": "Tools/ActionGuide/Orchestrator/Wait.md"})
        self.assertEqual(f.action(ownerQuestionPending=True), {"status": "ok", "action": "ASK_OWNER", "guidePath": "Tools/ActionGuide/Orchestrator/AskOwner.md"})
        self.assertEqual(f.action(hostFailure=True), {"status": "ok", "action": "RECONCILE", "guidePath": "Tools/ActionGuide/Orchestrator/Reconcile.md",
                                                     "reason": "Explicit unresolved host failure"})
        f.complete("E1")
        f.dispatch("Q1")
        f.review("Q1", "PASS")
        self.assertEqual(f.action(), {"status": "ok", "action": "ACCEPT_TICKET", "guidePath": "Tools/ActionGuide/Orchestrator/AcceptTicket.md", "ticketId": "T1"})

    def test_deferred_owner_question_keeps_non_native_worker_waiting(self):
        f = self.fixture
        f.start()
        f.dispatch("PM-INITIAL")
        created = self.call("create_message", assignmentId="PM-INITIAL", messageType="QUESTION",
                            content="Owner question", blocking=True)
        mid = created["message"].split(" | ", 1)[1]
        self.call("record_intake", outstandingQuestion={"messageId": mid, "content": "Owner question"})
        self.assertEqual(f.action(deferredOwnerMessageIds=[mid])["action"], "WAIT")

    def test_message_and_acknowledgment_contracts(self):
        f = self.fixture
        f.start()
        f.dispatch("PM-INITIAL")
        created = self.call("create_message", assignmentId="PM-INITIAL", messageType="QUESTION",
                            content="Full question", recommendation="Yes", blocking=True)
        self.assertEqual(set(created), {"status", "message"})
        mid = created["message"].split(" | ", 1)[1]
        self.assertEqual(f.action(), {"status": "ok", "action": "HANDLE_EVENT", "guidePath": "Tools/ActionGuide/Orchestrator/HandleEvent.md", "messageIds": [mid]})
        self.assertEqual(self.call("get_message", messageId=mid), {
            "status": "ok", "message": {"senderAssignmentId": "PM-INITIAL",
                "targetRole": "studio.orchestrator", "type": "QUESTION", "content": "Full question",
                "recommendation": "Yes", "blocking": True, "state": "pending"}})
        reply = self.call("get_reply_message", messageId=mid, content="Full answer")
        self.assertEqual(set(reply), {"status", "message", "recipient"})
        self.assertEqual(reply["recipient"], "worker-PM-INITIAL")
        rid = reply["message"].split(" | ", 1)[1]
        self.assertEqual(self.call("get_message", messageId=rid)["message"], {
            "targetRole": "production.project-manager", "type": "REPLY",
            "content": "Full answer", "replyTo": mid, "state": "pending"})
        for message_id in (mid, rid):
            self.assertEqual(self.call("get_message", messageId=message_id, handled=True), {"status": "ok"})
        self.assertEqual(self.call("get_message", messageId=rid)["message"]["state"], "handled")
        for action in ("report_blocker", "request_assignment_change"):
            output = self.call(action, assignmentId="PM-INITIAL", content="Needs attention")
            self.assertEqual(set(output), {"status", "message"})

    def test_mutation_acknowledgments(self):
        f = self.fixture
        f.plan(second=True)
        ack = {"status": "ok"}
        self.assertEqual(self.call("update_assignment", assignmentId="E1", task="Implement feature"), ack)
        new = self.call("insert_assignment", ticketId="T1", role="art", task="Prepare icons",
                        before="E1")["assignmentId"]
        self.assertEqual(self.call("remove_assignment", assignmentId=new), ack)
        self.assertEqual(self.call("update_ticket", ticketId="T1", title="New title"), ack)
        self.assertEqual(self.call("update_ticket_dependencies", ticketId="T2", blockedBy=["T1"]), ack)
        f.dispatch("E1")
        f.complete("E1")
        f.dispatch("Q1")
        f.review("Q1", "PASS")
        self.assertEqual(self.call("accept_ticket", ticketId="T1", evidence="review.md"), ack)
        self.assertEqual(self.call("set_workflow_state", state="paused", reason="Owner pause"), ack)
        self.assertEqual(f.action(), {"status": "ok", "action": "STOP", "guidePath": "Tools/ActionGuide/Orchestrator/Stop.md", "reason": "Owner pause"})

    def test_report_preserves_unresolved_rejection_then_omits_resolved_revision(self):
        f = self.fixture
        f.plan()
        f.dispatch("E1")
        self.call("submit_result", assignmentId="E1", result={
            "summary": "Implemented", "outputs": ["Inventory.cs"], "evidence": ["test.xml"],
            "limitations": ["Manual check required"], "internalDetails": "not needed in summary"})
        f.dispatch("Q1")
        f.review("Q1", "REJECT")
        report = self.call("build_final_report")
        self.assertEqual(report["tickets"][0]["reviews"][0]["verdict"], "REJECT")
        self.assertEqual(report["tickets"][0]["reviewFailureCount"], 1)
        self.assertNotIn("request", report)
        self.assertNotIn("criteria", report["tickets"][0])
        self.assertNotIn("internalDetails", report["tickets"][0]["deliverables"][0])
        fix, rereview = self.call("schedule_revision", ticketId="T1", responsibleRole="engineering",
                                   task="Correct failure")["assignmentIds"]
        f.dispatch(fix)
        f.complete(fix)
        f.dispatch(rereview)
        self.call("submit_review", assignmentId=rereview, verdict="PASS",
                  findings=["Corrected"], evidence=["review2.md"], candidateRevision="revision-2")
        self.call("accept_ticket", ticketId="T1", evidence="review2.md")
        helper = self.call("create_helper_assignment", role="design.game-design",
                           task="Clarify behavior", purpose="clarification")["assignmentId"]
        f.dispatch(helper)
        self.call("submit_result", assignmentId=helper, result={"summary": "Clarified behavior"})
        self.call("record_merge", evidence={"nonGit": True})
        report = self.call("build_final_report")
        self.assertEqual(report["state"], "done")
        self.assertEqual(report["merge"], {"nonGit": True})
        ticket = report["tickets"][0]
        self.assertEqual(ticket["state"], "accepted")
        self.assertEqual(ticket["acceptanceEvidence"], "review2.md")
        self.assertEqual([r["id"] for r in ticket["reviews"]], [rereview])
        self.assertEqual(ticket["reviews"][0]["candidateRevision"], "revision-2")
        self.assertEqual(ticket["deliverables"][0]["outputs"], ["Inventory.cs"])
        self.assertEqual(ticket["deliverables"][0]["limitations"], ["Manual check required"])
        self.assertTrue(ticket["deliverables"][0]["recordPath"].endswith("E1.json"))
        self.assertEqual(report["requestLevel"]["deliverables"][0]["id"], helper)
        self.assertNotIn("reviewFailureCount", ticket)

    def test_projection_does_not_mutate_original_or_hide_errors(self):
        internal = {"status": "ok", "action": "DISPATCH", "dispatch": ["A"],
                    "afterBatch": "WAIT", "slots": 3, "deferred": [{"id": "B", "reason": "capacity"}]}
        expected = dict(internal)
        self.assertEqual(public_output("get_next_action", {}, internal),
                         {"status": "ok", "action": "DISPATCH", "guidePath": "Tools/ActionGuide/Orchestrator/Dispatch.md", "dispatch": ["A"], "afterBatch": "WAIT",
                          "afterBatchGuidePath": "Tools/ActionGuide/Orchestrator/Wait.md"})
        self.assertEqual(internal, expected)
        error = {"status": "error", "message": "Actual error"}
        self.assertEqual(public_output("register_agent", {}, error), error)


if __name__ == "__main__":
    unittest.main()
