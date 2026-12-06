import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from dispatch_plan import plan_dispatch


def candidate(id, **overrides):
    return dict(id=id, ticketId=id, blockedBy=[], authorized=True,
                inputsReady=True) | overrides


def active(id, **overrides):
    return dict(id=id, ticketId=id) | overrides


def snapshot(**overrides):
    return dict(hostFreeSlots=3, activeWorkers=[], acceptedTickets=[], pendingEvents=[],
                controllerActionPending=False, ownerQuestionPending=False,
                hostFailure=False, candidates=[]) | overrides


def plan(**overrides):
    return plan_dispatch(snapshot(**overrides))


class DispatchPlanTests(unittest.TestCase):
    def test_pm_only(self):
        self.assertEqual(plan(candidates=[candidate("pm")])["afterBatch"], "WAIT")
        self.assertEqual(plan(candidates=[candidate("pm")])["dispatch"], ["pm"])

    def test_verified_idle_action(self):
        self.assertEqual(plan(idleAction="END_TURN", candidates=[candidate("pm")])["afterBatch"], "END_TURN")
        self.assertEqual(plan(idleAction="END_TURN", activeWorkers=[active("A")])["action"], "END_TURN")
        with self.assertRaises(ValueError):
            plan(idleAction="UNKNOWN", activeWorkers=[active("A")])

    def test_two_independent(self):
        result = plan(candidates=[candidate("A"), candidate("B")])
        self.assertEqual(result["dispatch"], ["A", "B"])
        self.assertEqual(result["afterBatch"], "WAIT")

    def test_production_omits_predicted_continuation(self):
        result = plan_dispatch(snapshot(candidates=[candidate("A"), candidate("B")],
                                        idleAction="END_TURN"), include_after_batch=False)
        self.assertEqual(result["dispatch"], ["A", "B"])
        self.assertNotIn("afterBatch", result)
        result = plan_dispatch(snapshot(activeWorkers=[active("A"), active("B")],
                                        idleAction="END_TURN"), include_after_batch=False)
        self.assertEqual(result["action"], "END_TURN")

    def test_studio_cap(self):
        self.assertEqual(plan(candidates=[candidate(x) for x in "ABCD"])["dispatch"], list("ABC"))

    def test_host_cap(self):
        self.assertEqual(plan(hostFreeSlots=1, candidates=[candidate(x) for x in "AB"])["dispatch"], ["A"])

    def test_existing_worker_reduces_slots(self):
        self.assertEqual(plan(activeWorkers=[active("X")], candidates=[candidate(x) for x in "ABC"])["dispatch"], list("AB"))

    def test_wait_while_active(self):
        self.assertEqual(plan(activeWorkers=[active("A")])["action"], "WAIT")

    def test_prerequisites_not_accepted(self):
        self.assertEqual(plan(activeWorkers=[active("A")], candidates=[candidate("B", blockedBy=["A"])])["action"], "WAIT")

    def test_prerequisites_accepted(self):
        self.assertEqual(plan(acceptedTickets=["A"], candidates=[candidate("B", blockedBy=["A"])])["dispatch"], ["B"])

    def test_unrelated_tickets_dispatch_without_resource_checks(self):
        result = plan(activeWorkers=[active("X")], candidates=[candidate("A"), candidate("B")])
        self.assertEqual(result["dispatch"], ["A", "B"])
        self.assertEqual(result["deferred"], [])

    def test_host_failure_blocks_dispatch(self):
        result = plan(hostFailure=True, candidates=[candidate("A")])
        self.assertEqual(result["action"], "RECONCILE")
        self.assertEqual(result["dispatch"], [])

    def test_one_worker_per_ticket(self):
        self.assertEqual(plan(activeWorkers=[active("A")], candidates=[candidate("B", ticketId="A")])["action"], "WAIT")

    def test_pending_event_before_dispatch(self):
        self.assertEqual(plan(pendingEvents=["handoff"], candidates=[candidate("B")])["action"], "HANDLE_EVENT")

    def test_controller_review_before_yield(self):
        self.assertEqual(plan(controllerActionPending=True, activeWorkers=[active("A")])["action"], "HANDLE_EVENT")

    def test_owner_question_after_dispatch(self):
        self.assertEqual(plan(ownerQuestionPending=True, candidates=[candidate("B")])["afterBatch"], "ASK_OWNER")

    def test_owner_question_without_dispatch(self):
        self.assertEqual(plan(ownerQuestionPending=True)["action"], "ASK_OWNER")

    def test_host_failure(self):
        self.assertEqual(plan(hostFailure=True, activeWorkers=[active("A")])["action"], "RECONCILE")

    def test_no_workers_no_ready_work(self):
        self.assertEqual(plan(hostFreeSlots=0, candidates=[candidate("A")])["action"], "STOP")

    def test_unauthorized_and_unready(self):
        self.assertEqual(plan(candidates=[candidate("A", authorized=False), candidate("B", inputsReady=False)])["action"], "STOP")

    def test_duplicate_candidate_invalid(self):
        with self.assertRaises(ValueError):
            plan(candidates=[candidate("A"), candidate("A")])

    def test_invalid_capacity(self):
        for value in (-1, True, 1.5):
            with self.subTest(value=value), self.assertRaises(ValueError):
                plan(hostFreeSlots=value)


class CliTests(unittest.TestCase):
    def invoke(self, *args, data=None):
        return subprocess.run([sys.executable, str(Path(__file__).with_name("plan.py")), *args],
                              input=data, capture_output=True, check=False)

    def test_stdin(self):
        result = self.invoke(data=json.dumps(snapshot(candidates=[candidate("A"), candidate("B")])).encode())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["dispatch"], ["A", "B"])

    def test_file_with_bom(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "snapshot.json"
            path.write_text(json.dumps(snapshot()), encoding="utf-8-sig")
            result = self.invoke(str(path))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["action"], "STOP")

    def test_invalid_json(self):
        result = self.invoke(data=b"{")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b"")
        self.assertIn(b"AgentStudio dispatch planner:", result.stderr)


if __name__ == "__main__":
    unittest.main()
