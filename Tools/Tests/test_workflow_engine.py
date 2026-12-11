"""Workflow simulations use no model calls or actual host operations."""
import concurrent.futures
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

STUDIO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STUDIO / "Tools/Core"))
sys.path.insert(0, str(STUDIO / "Tools"))
from json_store import Store, atomic_write, read
from workflow_engine import Engine
from relocate_tools import preview, apply


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "AgentWorkspace"
        self.project = Path(self.temp.name)
        self.engine = Engine(self.root)
        self.store = self.engine.store
        self.request = "REQ-1"
        atomic_write(self.store.root / "Setup.json", {
            "status": "complete", "schemaVersion": 1, "policyVersion": "agent-tiers-skills-v2",
            "revision": "setup-1", "verifiedAtUtc": "2026-12-02T08:00:00Z",
            "consentReference": "test authorization", "projectRoot": str(self.project), "documentRoot": str(self.root),
            "studioRoot": str(STUDIO), "tiers": {x: {"model": "test-model", "reasoningEffort": "medium"}
                for x in ("High", "Medium", "Low")}, "skillSetup": {"repository": "test repo", "installationMethod": "test",
                           "installationLocation": "test path", "allSkillsVerified": True,
                           "configurationPaths": {"tracker": "test tracker"}, "setupSkillOutcome": "verified"},
            "hostCapabilities": {"host": "test", "supportedControls": ["spawn"], "evidence": "verified"}
        })

    def call(self, op, **data):
        return self.engine.run(op, {"requestId": self.request, **data})

    def start(self):
        self.call("start_request", request="Implement feature", projectRoot=str(self.project))

    def action(self, slots=3, **kwargs):
        return self.call("get_next_action", hostFreeSlots=slots, **kwargs)

    def dispatch(self, aid):
        payload = self.call("get_spawn_sub_agent_message", assignmentId=aid)
        self.assertTrue(payload["freshContext"])
        self.assertIn("Read and follow your global role:", payload["message"])
        self.assertEqual(set(payload), {"status", "name", "model", "reasoningEffort", "freshContext", "message"})
        self.assertEqual(self.call("register_agent", assignmentId=aid, workerId="worker-" + aid), {"status": "ok"})
        return payload

    def plan(self, second=False):
        self.start()
        self.assertEqual(self.action()["dispatch"], ["PM-INITIAL"])
        self.dispatch("PM-INITIAL")
        self.call("record_intake", confirmed=True, testingSeams="Approved", ticketBreakdown="Approved")
        tickets = [{"id": "T1", "title": "Implement", "blockedBy": [], "accountableRole": "engineering",
                    "criteria": ["Behavior"], "documentPath": "T1.md",
                    "assignments": [{"id": "E1", "role": "Engineer", "task": "Implement"},
                                    {"id": "Q1", "role": "QA", "task": "Verify"}]}]
        if second:
            tickets.append({"id": "T2", "title": "Integrate", "blockedBy": ["T1"],
                            "accountableRole": "engineering", "criteria": ["Integration"],
                            "documentPath": "T2.md", "assignments": [
                                {"id": "E2", "role": "engineering", "task": "Integrate"},
                                {"id": "Q2", "role": "qa", "task": "Verify integration"}]})
        self.call("submit_work_plan", tickets=tickets, specPath="Spec.md",
                  handoffPath="Handoff.md", disciplineAssessment={"engineering": "required", "qa": "required"})
        self.assertEqual(self.action()["action"], "ACCEPT_PLAN")
        self.call("accept_work_plan")

    def complete(self, aid):
        self.call("submit_result", assignmentId=aid, result={"summary": "Implemented", "evidence": ["test.xml"]})

    def review(self, aid, verdict):
        self.call("submit_review", assignmentId=aid, verdict=verdict,
                  findings=["Observed behavior"], evidence=["review.md"], candidateRevision="revision-1")

    def test_enabled_wake_flag_selects_end_turn(self):
        path = self.store.root / "Setup.json"
        setup = read(path)
        setup["hostCapabilities"]["host"] = "Codex CLI"
        setup["codexEventWake"] = {"schemaVersion": 1, "state": "verified", "mode": "native",
                                   "hostVersion": "test", "configScope": "user",
                                   "evidence": {"wakeOnAgentMessages": True}}
        atomic_write(path, setup)
        self.start()
        for host in ("Codex", "Codex CLI", "OpenAI Codex App", "CODEX IDE"):
            with self.subTest(host=host):
                setup["hostCapabilities"]["host"] = host
                atomic_write(path, setup)
                self.assertEqual(self.action()["dispatch"], ["PM-INITIAL"])
                self.assertNotIn("afterBatch", self.action())
        self.dispatch("PM-INITIAL")
        for host in ("Codex", "Codex CLI", "OpenAI Codex App", "CODEX IDE"):
            with self.subTest(host=host):
                setup["hostCapabilities"]["host"] = host
                atomic_write(path, setup)
                self.assertEqual(self.action()["action"], "END_TURN")
        setup["hostCapabilities"]["host"] = "Claude Code"
        atomic_write(path, setup)
        self.assertEqual(self.action()["action"], "WAIT")
        setup["hostCapabilities"]["host"] = "Codex CLI"
        setup["codexEventWake"]["needsVerification"] = True
        atomic_write(path, setup)
        self.assertEqual(self.action()["action"], "WAIT")
        setup["codexEventWake"].update(state="declined", mode="bounded", needsVerification=False)
        atomic_write(path, setup)
        self.assertEqual(self.action()["action"], "WAIT")
        del setup["codexEventWake"]
        atomic_write(path, setup)
        self.assertEqual(self.action()["action"], "WAIT")

    def test_setup_ready_and_missing(self):
        self.assertEqual(self.call("get_setup_guide_if_necessary", projectRoot=str(self.project))["action"], "READY")
        self.assertEqual(self.call("get_setup_guide_if_necessary", projectRoot=str(self.project),
                                   hostControlsChanged=True)["action"], "SETUP_REQUIRED")
        (self.store.root / "Setup.json").unlink()
        self.assertEqual(self.call("get_setup_guide_if_necessary", projectRoot=str(self.project))["action"], "SETUP_REQUIRED")

    def test_dependency_review_merge(self):
        self.plan(second=True)
        self.assertEqual(self.action()["dispatch"], ["E1"])
        payload = self.dispatch("E1")
        self.assertIn("Engineering.md", payload["message"])
        self.assertIn("LocalRoles", payload["message"])
        self.assertNotIn("GetAssignment.md", payload["message"])
        self.assertIn(str(STUDIO / "Workflows/AllWorker/Worker-Communication.md"), payload["message"])
        self.assertNotIn("spawn_sub_agent.md", payload["message"])
        self.assertNotIn("Task:", payload["message"])
        self.complete("E1")
        self.assertEqual(self.action()["dispatch"], ["Q1"])
        self.dispatch("Q1")
        self.review("Q1", "PASS")
        self.assertEqual(self.action()["action"], "ACCEPT_TICKET")
        self.call("accept_ticket", ticketId="T1", evidence="review.md")
        self.assertEqual(self.action()["dispatch"], ["E2"])
        self.dispatch("E2")
        self.complete("E2")
        self.dispatch("Q2")
        self.review("Q2", "PASS")
        self.call("accept_ticket", ticketId="T2", evidence="review.md")
        self.assertEqual(self.action()["action"], "MERGE")
        self.call("record_merge", evidence={"nonGit": True})
        self.assertEqual(self.action()["action"], "COMPLETE")
        self.assertTrue(self.store.assignment(self.request, "T1", "E1").exists())

    def test_third_rejection_and_recovery(self):
        self.plan()
        self.dispatch("E1")
        self.complete("E1")
        reviewer = "Q1"
        for failure in range(1, 4):
            self.dispatch(reviewer)
            self.review(reviewer, "REJECT")
            t = read(self.store.ticket(self.request, "T1"))
            self.assertEqual(t["reviewFailureCount"], failure)
            if failure < 3:
                self.assertEqual(self.action()["action"], "SCHEDULE_REVISION")
                fix, reviewer = self.call("schedule_revision", ticketId="T1", responsibleRole="engineering",
                                          task="Correct observed failure")["assignmentIds"]
                self.dispatch(fix)
                self.complete(fix)
            else:
                self.assertEqual(t["state"], "paused")
                with self.assertRaises(ValueError):
                    self.call("schedule_revision", ticketId="T1", responsibleRole="engineering", task="Fix")
                self.call("schedule_revision", ticketId="T1", responsibleRole="engineering",
                          task="Owner authorized fix", ownerAuthorization="owner decision 3")

    def test_messages_and_checkpoint(self):
        self.start()
        self.dispatch("PM-INITIAL")
        m = self.call("create_message", assignmentId="PM-INITIAL", messageType="QUESTION",
                      content="Should inventory be limited?", recommendation="Yes", blocking=True)
        self.assertEqual(self.action()["messageIds"], [m["message"].split(" | ", 1)[1]])
        self.assertEqual(self.call("get_message", messageId=m["message"].split(" | ", 1)[1])["message"]["content"],
                         "Should inventory be limited?")
        reply = self.call("get_reply_message", messageId=m["message"].split(" | ", 1)[1], content="Yes")
        self.assertEqual(reply["recipient"], "worker-PM-INITIAL")
        self.call("get_message", messageId=m["message"].split(" | ", 1)[1], handled=True)
        self.call("get_message", messageId=reply["message"].split(" | ", 1)[1], handled=True)
        self.call("save_checkpoint", assignmentId="PM-INITIAL", checkpoint={"nextAction": "Continue planning"})
        self.call("recover_assignment", assignmentId="PM-INITIAL", mode="replace", verifiedStopped=True)
        self.assertEqual(self.action()["dispatch"], ["PM-INITIAL"])
        p = self.call("get_assignment", assignmentId="PM-INITIAL")["assignment"]
        self.assertEqual(p["checkpoint"]["nextAction"], "Continue planning")
        self.assertNotIn("attempts", p)
        self.assertEqual(p["recovery"]["state"], "working")
        recovery = self.call("get_assignment_recovery", assignmentId="PM-INITIAL")
        self.assertEqual(len(recovery["attempts"]), 1)
        self.assertEqual(recovery["checkpoint"], p["checkpoint"])

    def test_routed_message_and_compact_assignment(self):
        self.plan()
        self.dispatch("E1")
        m = self.call("create_message", assignmentId="E1", messageType="CLARIFICATION",
                      content="Clarify design", targetRole="design.game-design")
        self.assertEqual(self.action(eventMessageIds=[m["message"].split(" | ", 1)[1]])["messageIds"], [m["message"].split(" | ", 1)[1]])
        self.complete("E1")
        assignment = self.call("get_assignment", assignmentId="Q1")
        self.assertNotIn("request", assignment)
        self.assertTrue(assignment["priorResults"][0]["recordPath"].endswith("E1.json"))

    def test_pm_spawn_and_compact_request(self):
        self.call("start_request", request="Build inventory", projectRoot=str(self.project),
                  references=["Design.md"])
        payload = self.dispatch("PM-INITIAL")
        for fragment in ("Task:", "Request:", "References:", "Build inventory", "Design.md"):
            self.assertNotIn(fragment, payload["message"])
        output = self.call("get_assignment", assignmentId="PM-INITIAL")
        self.assertEqual(output["request"], "Build inventory")
        self.assertEqual(output["references"], ["Design.md"])
        self.assertEqual(output["assignment"], {"id": "PM-INITIAL", "task": "Perform PM intake"})
        self.assertEqual(set(output), {"status", "assignment", "recordPath", "request", "references", "guidePath"})
        self.assertEqual(output["guidePath"], "Tools/ActionGuide/Project-Manager/Intake.md")
        self.assertEqual(read(self.store.find_assignment(self.request, "PM-INITIAL"))["role"],
                         "production.project-manager")

    def test_compact_ticket_and_helper_context(self):
        self.plan(second=True)
        self.call("update_assignment", assignmentId="E1", inputs=["Design.md"],
                  expectedOutput="Code")
        self.dispatch("E1")
        output = self.call("get_assignment", assignmentId="E1")
        self.assertEqual(output["assignment"], {"id": "E1", "task": "Implement",
                         "ticketId": "T1", "review": False, "inputs": ["Design.md"],
                         "expectedOutput": "Code"})
        self.assertEqual(output["ticket"], {"title": "Implement", "criteria": ["Behavior"],
                         "documentPath": "T1.md"})
        self.assertEqual(output["specPath"], "Spec.md")
        self.assertEqual(set(output), {"status", "assignment", "ticket", "recordPath", "specPath"})
        other = self.call("get_assignment", assignmentId="E2")
        self.assertEqual(other["ticket"]["blockedBy"], ["T1"])
        helper_id = self.call("create_helper_assignment", role="design.game-design",
                              task="Clarify behavior", purpose="clarification",
                              inputs=["Design.md"])["assignmentId"]
        helper = self.call("get_assignment", assignmentId=helper_id)
        self.assertEqual(helper["assignment"]["purpose"], "clarification")
        self.assertEqual(helper["assignment"]["inputs"], ["Design.md"])
        self.assertEqual(helper["request"], "Implement feature")
        self.assertNotIn("ticket", helper)
        self.assertNotIn("references", helper)

    def test_revision_context_and_non_qa_review(self):
        self.plan()
        self.call("update_assignment", assignmentId="Q1", role="engineering", review=True)
        self.dispatch("E1")
        self.complete("E1")
        self.dispatch("Q1")
        reviewer = self.call("get_assignment", assignmentId="Q1")
        self.assertTrue(reviewer["assignment"]["review"])
        self.assertNotIn("role", reviewer["assignment"])
        self.assertEqual(reviewer["priorResults"][0]["summary"], "Implemented")
        self.assertNotIn("evidence", reviewer["priorResults"][0])
        self.review("Q1", "REJECT")
        fix, rereview = self.call("schedule_revision", ticketId="T1", responsibleRole="engineering",
                                  task="Correct failure")["assignmentIds"]
        self.dispatch(fix)
        context = self.call("get_assignment", assignmentId=fix)
        self.assertFalse(context["assignment"]["review"])
        rejected = context["priorResults"][-1]
        self.assertEqual(rejected["findings"], ["Observed behavior"])
        self.assertEqual(rejected["evidence"], ["review.md"])
        self.assertEqual(rejected["candidateRevision"], "revision-1")
        self.complete(fix)
        self.dispatch(rereview)
        context = self.call("get_assignment", assignmentId=rereview)
        self.assertTrue(context["assignment"]["review"])
        self.assertIn(fix, context["assignment"]["inputs"])
        self.assertEqual(context["priorResults"][-2]["findings"], ["Observed behavior"])
        self.assertEqual(context["priorResults"][-1]["id"], fix)

    def test_recovery_context_excludes_task_and_stale_session(self):
        self.plan()
        self.call("get_spawn_sub_agent_message", assignmentId="E1")
        reserved = self.call("get_assignment_recovery", assignmentId="E1")
        self.assertEqual(reserved, {"status": "ok", "assignmentId": "E1",
                                   "state": "reserved", "workerId": None})
        self.call("register_agent", assignmentId="E1", workerId="old-worker", sessionId="old-session")
        self.call("save_checkpoint", assignmentId="E1", checkpoint={"nextAction": "Resume",
                  "pendingOperations": ["Test run"]})
        before = self.store.find_assignment(self.request, "E1").read_bytes()
        recovery = self.call("get_assignment_recovery", assignmentId="E1")
        self.assertEqual(recovery["sessionId"], "old-session")
        self.assertEqual(recovery["workerId"], "old-worker")
        self.assertEqual(recovery["checkpoint"]["pendingOperations"], ["Test run"])
        self.assertEqual(set(recovery), {"status", "assignmentId", "state", "workerId",
                                        "sessionId", "checkpoint"})
        self.assertEqual(self.store.find_assignment(self.request, "E1").read_bytes(), before)
        self.call("recover_assignment", assignmentId="E1", mode="replace", verifiedStopped=True,
                  reason="Process stopped")
        recovery = self.call("get_assignment_recovery", assignmentId="E1")
        self.assertIsNone(recovery["workerId"])
        self.assertNotIn("sessionId", recovery)
        self.assertEqual(recovery["attempts"][0]["workerId"], "old-worker")
        self.assertNotIn("checkpoint", recovery["attempts"][0])
        self.dispatch("E1")
        context = self.call("get_assignment", assignmentId="E1")["assignment"]
        self.assertEqual(context["checkpoint"]["nextAction"], "Resume")
        self.assertEqual(context["recovery"], {"state": "working", "reason": "Process stopped"})
        self.assertNotIn("workerId", context)

    def test_assignment_insert_and_dependency_cycle(self):
        self.plan(second=True)
        self.call("insert_assignment", ticketId="T1", role="art", task="Prepare icons",
                  assignmentId="ART1", before="E1")
        self.assertEqual(self.action()["dispatch"], ["ART1"])
        with self.assertRaises(ValueError):
            self.call("update_ticket_dependencies", ticketId="T1", blockedBy=["T2"])
        self.call("remove_assignment", assignmentId="ART1")
        self.assertEqual(self.action()["dispatch"], ["E1"])

    def test_global_capacity(self):
        for index in range(3):
            rid = "OTHER-" + str(index)
            self.engine.run("start_request", {"requestId": rid, "request": "Task", "projectRoot": str(self.project)})
            self.engine.run("get_spawn_sub_agent_message", {"requestId": rid, "assignmentId": "PM-INITIAL"})
        self.start()
        stopped = self.action()
        self.assertEqual(stopped["action"], "STOP")
        self.assertNotIn("dispatch", stopped)
        self.assertNotIn("slots", stopped)
        self.assertTrue(stopped["reason"])
        self.assertEqual(stopped["deferred"][0]["reason"], "capacity")
        with self.assertRaises(ValueError):
            self.call("get_spawn_sub_agent_message", assignmentId="PM-INITIAL")

    def test_concurrent_writes_and_visible_locks(self):
        self.start()
        def write(i):
            return Engine(self.root).run("record_intake", {"requestId": self.request, "decision": {"number": i}})
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            list(pool.map(write, range(20)))
        self.assertEqual({d["number"] for d in read(self.store.intake(self.request))["decisions"]}, set(range(20)))
        with self.store.lock(self.store.intake(self.request), "test", timeout=0.1):
            locks = self.call("list_locks")["locks"]
            self.assertTrue(any(x.get("file", "").endswith("Intake.json") for x in locks))
            with self.assertRaises(TimeoutError):
                with self.store.lock(self.store.intake(self.request), "test2", timeout=0.1):
                    pass
        self.assertEqual(self.call("list_locks")["locks"], [])

    def test_cli_contract(self):
        catalog = read(STUDIO / "Tools/Core/tool_catalog.json")
        for entry in catalog.values():
            self.assertTrue((STUDIO / entry["script"]).is_file())
            self.assertTrue((STUDIO / entry["guide"]).is_file())
        script = STUDIO / catalog["get_status"]["script"]
        result = subprocess.run([sys.executable, "-B", str(script), "--document-root", str(self.root)],
                                input=b"{}", capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(set(json.loads(result.stdout)), {"NextAction"})
        self.assertTrue(json.loads(result.stdout)["NextAction"].endswith("(empty)"))
        self.start()
        script = STUDIO / catalog["get_assignment_recovery"]["script"]
        result = subprocess.run([sys.executable, "-B", str(script), "--document-root", str(self.root),
                                 "--request-id", self.request, "--assignment-id", "PM-INITIAL"],
                                input=b"", capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(set(json.loads(result.stdout)), {"NextAction"})
        self.assertIn("state: pending", json.loads(result.stdout)["NextAction"])
        result = subprocess.run([sys.executable, "-B", str(script), "--document-root", str(self.root),
                                 "--request-id", self.request, "--assignment-id", "MISSING"],
                                input=b"", capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(set(json.loads(result.stdout)), {"NextAction"})
        self.assertIn("MISSING", json.loads(result.stdout)["NextAction"])


class RelocationTests(unittest.TestCase):
    def test_spawn_supplied_worker_guide_is_counted_without_role_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def write(path, content):
                p = root / path
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(content, encoding="utf-8")
            write("Roles/Orchestrator.md", "# Orchestrator\n")
            write("Roles/Engineering.md", "# Engineering\n")
            write("Roles/QA.md", "# QA\n")
            write("Workflows/AllWorker/Worker-Communication.md",
                  "# Worker communication\n\n"
                  "[GetAssignment](../../Tools/AllRole/GetAssignment.md)\n")
            write("Workflows/Orchestrator/spawn_sub_agent.md",
                  "# Spawn\n\n## Standalone helpers\n"
                  "[Standalone](../AllWorker/Standalone-Worker-Communication.md)\n")
            write("Workflows/AllWorker/Standalone-Worker-Communication.md",
                  "# Standalone worker communication\n")
            write("Tools/AllRole/GetAssignment.md", "# GetAssignment\n")
            write("Tools/AllRole/get_assignment.py", "")
            atomic_write(root / "Tools/Core/tool_catalog.json", {"get_assignment": {
                "guide": "Tools/AllRole/GetAssignment.md",
                "script": "Tools/AllRole/get_assignment.py"}})
            plan = preview(root)
            self.assertEqual(plan["usage"]["get_assignment"], ["Engineering", "QA"])
            self.assertEqual(plan["moves"], {
                "Tools/AllRole/GetAssignment.md": "Tools/AllWorker/GetAssignment.md",
                "Tools/AllRole/get_assignment.py": "Tools/AllWorker/get_assignment.py",
            })
            apply(root, plan)
            self.assertEqual(preview(root)["moves"], {})
            # New workers automatically receive Worker-Communication.md.
            write("Roles/Future-Worker.md", "# Future Worker\n")
            self.assertEqual(preview(root)["usage"]["get_assignment"],
                             ["Engineering", "Future-Worker", "QA"])
            self.assertEqual(preview(root)["moves"], {})
            # Orchestrator usage changes the folder back to AllRole.
            write("Roles/Orchestrator.md", "[Assignment](../Tools/AllWorker/GetAssignment.md)\n")
            plan = preview(root)
            self.assertEqual(plan["moves"], {
                "Tools/AllWorker/GetAssignment.md": "Tools/AllRole/GetAssignment.md",
                "Tools/AllWorker/get_assignment.py": "Tools/AllRole/get_assignment.py",
            })

    def test_preview_apply_and_second_preview(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def write(path, text):
                p = root / path
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text, encoding="utf-8")
            write("Roles/Engineering.md", "# Engineering\n[Tool](../Tools/Orchestrator/Example.md)\n")
            write("Roles/QA.md", "# QA\n")
            write("Tools/Orchestrator/Example.md", "# Example\nRun Tools/Orchestrator/example.py\n")
            write("Tools/Orchestrator/example.py", "from cli import main\n")
            atomic_write(root / "Tools/Core/tool_catalog.json", {"example": {
                "guide": "Tools/Orchestrator/Example.md", "script": "Tools/Orchestrator/example.py"}})
            plan = preview(root)
            self.assertEqual(plan["usage"]["example"], ["Engineering"])
            apply(root, plan)
            self.assertTrue((root / "Tools/Engineering/Example.md").exists())
            self.assertIn("Tools/Engineering/Example.md", (root / "Roles/Engineering.md").read_text())
            self.assertEqual(preview(root)["moves"], {})


if __name__ == "__main__":
    unittest.main()
