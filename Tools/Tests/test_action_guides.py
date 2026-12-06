"""Verify runtime guide paths, routing and relocation reachability."""
from pathlib import Path
import tempfile
import unittest

import test_workflow_engine
from action_guides import (ORCHESTRATOR_GUIDES, PM_GUIDES, action_guide, assignment_guide,
                           WORKER_COMMUNICATION_GUIDE, STANDALONE_WORKER_COMMUNICATION_GUIDE,
                           guides_for_role, worker_communication_guide)
from output_projection import public_output
from relocate_tools import preview, apply, reachability, files
from json_store import atomic_write

STUDIO = Path(__file__).resolve().parents[2]


class ActionGuideTests(unittest.TestCase):
    def test_all_action_paths_and_dispatch_replanning(self):
        self.assertEqual(set(ORCHESTRATOR_GUIDES), {
            "DISPATCH", "HANDLE_EVENT", "ACCEPT_PLAN", "ACCEPT_TICKET",
            "SCHEDULE_REVISION", "ASK_OWNER", "WAIT", "END_TURN", "RECONCILE",
            "MERGE", "COMPLETE", "STOP"})
        for action, expected in ORCHESTRATOR_GUIDES.items():
            with self.subTest(action=action):
                output = public_output("get_next_action", {}, {"status": "ok", "action": action})
                self.assertEqual(output["guidePath"], expected)
                self.assertTrue((STUDIO / expected).is_file())
        output = public_output("get_next_action", {}, {"status": "ok", "action": "DISPATCH",
            "dispatch": ["A"], "afterBatch": "WAIT"})
        self.assertEqual(output, {"status": "ok", "action": "DISPATCH",
                                 "guidePath": action_guide("DISPATCH"), "dispatch": ["A"]})
        guide = (STUDIO / action_guide("DISPATCH")).read_text(encoding="utf-8")
        self.assertIn("Step 2: Run [GetNextAction]", guide)
        self.assertNotIn("facts remain unchanged", guide)

    def test_pm_assignment_guides(self):
        fixture = test_workflow_engine.EngineTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        fixture.start()
        initial = fixture.call("get_assignment", assignmentId="PM-INITIAL")
        self.assertEqual(initial["guidePath"], PM_GUIDES["intake"])
        helper = fixture.call("create_helper_assignment", role="pm",
                              task="Reconcile", purpose="reconciliation")["assignmentId"]
        self.assertEqual(fixture.call("get_assignment", assignmentId=helper)["guidePath"],
                         PM_GUIDES["reconciliation"])
        self.assertIsNone(assignment_guide({"role": "engineering", "id": "E1"}))
        for path in PM_GUIDES.values():
            self.assertTrue((STUDIO / path).is_file())

    def test_worker_guides_are_independent_delegated_reads(self):
        self.assertEqual(worker_communication_guide(), WORKER_COMMUNICATION_GUIDE)
        reached, roles = reachability(STUDIO, files(STUDIO))
        for guide in (WORKER_COMMUNICATION_GUIDE, STANDALONE_WORKER_COMMUNICATION_GUIDE):
            self.assertTrue((STUDIO / guide).is_file())
            self.assertEqual(reached[guide], roles - {"Orchestrator"})
            self.assertNotIn(guide, guides_for_role("Orchestrator"))
        spawn = (STUDIO / "Workflows/Orchestrator/spawn_sub_agent.md").read_text(encoding="utf-8")
        self.assertNotIn("## Worker communication", spawn)
        self.assertNotIn("## Standalone worker communication", spawn)
        self.assertIn("Standalone-Worker-Communication.md", spawn)

    def test_repository_tool_relocation_is_stable(self):
        plan = preview(STUDIO)
        self.assertEqual(plan["moves"], {})
        self.assertEqual(plan["usage"]["get_next_action"], ["Orchestrator"])
        self.assertEqual(plan["usage"]["record_intake"], ["Orchestrator"])
        self.assertIn("Orchestrator", plan["usage"]["get_message"])

    def test_dynamic_dependencies_and_fixed_guides(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def write(path, content):
                p = root / path
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(content, encoding="utf-8")
            write("Roles/Orchestrator.md", "# Orchestrator\n")
            write("Roles/Project-Manager.md", "# PM\n")
            write("Roles/Engineering.md", "# Engineering\n")
            guides = ((ORCHESTRATOR_GUIDES["ACCEPT_TICKET"], "AcceptTicket"),
                      (PM_GUIDES["reconciliation"], "UpdateTicket"))
            tools = {}
            for guide, tool in guides:
                write(guide, f"[{tool}](../../{tool}.md)\n")
                write(f"Tools/{tool}.md", f"# {tool}\n")
                write(f"Tools/{tool}.py", "")
                tools[tool] = {"guide": f"Tools/{tool}.md", "script": f"Tools/{tool}.py"}
            atomic_write(root / "Tools/Core/tool_catalog.json", tools)
            plan = preview(root)
            self.assertEqual(plan["usage"]["AcceptTicket"], ["Orchestrator"])
            self.assertEqual(plan["usage"]["UpdateTicket"], ["Project-Manager"])
            self.assertFalse(any(p.startswith("Tools/ActionGuide/") for p in plan["moves"]))
            apply(root, plan)
            for guide, _ in guides:
                self.assertTrue((root / guide).is_file())
            self.assertEqual(preview(root)["moves"], {})


if __name__ == "__main__":
    unittest.main()
