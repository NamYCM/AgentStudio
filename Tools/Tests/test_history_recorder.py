"""History uses real tool calls but no native agent execution."""
from contextlib import redirect_stderr
from datetime import datetime
import concurrent.futures
import io
import json
import unittest
from unittest.mock import patch

import test_workflow_engine
from workflow_engine import Engine


class HistoryTests(unittest.TestCase):
    def setUp(self):
        self.fixture = test_workflow_engine.EngineTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.engine = self.fixture.engine
        self.store = self.fixture.store
        self.request = self.fixture.request
        self.path = self.store.request_dir(self.request) / "History.jsonl"

    def call(self, action, **data):
        return self.fixture.call(action, **data)

    def events(self):
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines()]

    def start(self):
        self.fixture.start()

    def test_request_spawn_registration_message_reply_and_handling(self):
        self.start()
        self.fixture.action()
        payload = self.call("get_spawn_sub_agent_message", assignmentId="PM-INITIAL",
                            individualName="John")
        self.call("register_agent", assignmentId="PM-INITIAL", workerId="worker123")
        question = "Có giới hạn không?\nShould capacity be limited?"
        msg = self.call("create_message", assignmentId="PM-INITIAL", messageType="QUESTION",
                        content=question, recommendation="Yes", blocking=True)
        before = self.path.read_bytes()
        self.call("get_message", messageId=msg["message"].split(" | ", 1)[1])
        self.call("get_assignment", assignmentId="PM-INITIAL")
        self.call("get_assignment_recovery", assignmentId="PM-INITIAL")
        self.call("get_status")
        self.assertEqual(self.path.read_bytes(), before)
        reply = self.call("get_reply_message", messageId=msg["message"].split(" | ", 1)[1], content="Yes: 30 slots.")
        self.call("get_message", messageId=msg["message"].split(" | ", 1)[1], handled=True)
        self.call("get_message", messageId=reply["message"].split(" | ", 1)[1], handled=True)
        rows = self.events()
        self.assertEqual([r["event"] for r in rows],
                         ["REQUEST_RECEIVED", "NEXT_ACTION", "SPAWN_MESSAGE_GENERATED",
                          "AGENT_REGISTERED", "QUESTION", "REPLY", "MESSAGE_HANDLED", "MESSAGE_HANDLED"])
        self.assertEqual(rows[0]["message"], "Implement feature")
        self.assertEqual(rows[0]["from"], "Role:User")
        self.assertEqual(rows[2]["message"], payload["message"])
        self.assertEqual(rows[2]["data"]["delivery"], "prepared")
        self.assertEqual(rows[3]["data"]["delivery"], "worker-registered")
        pm = "Role:PM-Name:John-AssignmentId:PM-INITIAL-WorkerId:worker123"
        self.assertEqual(rows[4]["from"], pm)
        self.assertEqual(rows[4]["to"], "Role:Orchestrator")
        self.assertEqual(rows[4]["message"], question)
        self.assertEqual(rows[5]["from"], "Role:Orchestrator")
        self.assertEqual(rows[5]["to"], pm)
        self.assertEqual(rows[5]["message"], "Yes: 30 slots.")
        self.assertEqual(rows[5]["data"]["delivery"], "prepared")
        self.assertEqual(rows[7]["data"]["delivery"], "marked-handled")
        self.assertEqual(rows[1]["data"]["output"]["slots"], 3)
        self.assertEqual(rows[2]["data"]["output"]["assignmentId"], "PM-INITIAL")
        self.assertEqual(rows[3]["data"]["output"]["workerId"], "worker123")
        self.assertEqual(rows[4]["data"]["output"]["messageId"], msg["message"].split(" | ", 1)[1])
        self.assertEqual(rows[6]["data"]["output"]["message"]["content"], question)
        self.assertEqual(rows[7]["data"]["output"]["message"]["content"], "Yes: 30 slots.")
        self.assertEqual([r["sequence"] for r in rows], list(range(1, len(rows) + 1)))
        for r in rows:
            self.assertEqual(r["requestId"], self.request)
            self.assertIsInstance(r["from"], str)
            self.assertIsInstance(r["to"], str)
            self.assertIsNotNone(datetime.fromisoformat(r["timestamp"]).utcoffset())

    def test_plan_result_review_and_revision(self):
        self.fixture.plan()
        self.fixture.dispatch("E1")
        self.fixture.complete("E1")
        self.fixture.dispatch("Q1")
        self.fixture.review("Q1", "REJECT")
        self.call("schedule_revision", ticketId="T1", responsibleRole="engineering", task="Fix")
        rows = self.events()
        by_event = {r["event"]: r for r in rows}
        self.assertIn("PLAN_ACCEPTED", by_event)
        self.assertEqual(by_event["PLAN_SUBMITTED"]["message"], "PLAN_SUBMITTED | " + self.request)
        self.assertEqual(by_event["PLAN_SUBMITTED"]["data"]["input"]["tickets"][0]["id"], "T1")
        self.assertEqual(by_event["RESULT_SUBMITTED"]["data"]["input"]["result"]["summary"], "Implemented")
        self.assertEqual(by_event["REVIEW_SUBMITTED"]["data"]["input"]["verdict"], "REJECT")
        self.assertIn("REVISION_SCHEDULED", by_event)
        self.assertEqual(by_event["SPAWN_MESSAGE_GENERATED"]["to"], "Role:QA-AssignmentId:Q1")

    def test_internal_message_tools_not_duplicated(self):
        self.start()
        self.fixture.dispatch("PM-INITIAL")
        self.call("report_blocker", assignmentId="PM-INITIAL", content="No tool")
        self.call("request_assignment_change", assignmentId="PM-INITIAL", content="Need QA")
        rows = self.events()
        self.assertEqual([r["event"] for r in rows][-2:], ["BLOCKER", "REQUEST_ASSIGNMENT_CHANGE"])
        self.assertEqual([r["tool"] for r in rows][-2:], ["ReportBlocker", "RequestAssignmentChange"])

    def test_automatic_review_notification_is_distinct(self):
        self.fixture.plan()
        self.fixture.dispatch("E1")
        self.fixture.complete("E1")
        self.fixture.dispatch("Q1")
        self.fixture.review("Q1", "UNVERIFIED")
        events = [r["event"] for r in self.events()]
        self.assertEqual(events.count("REVIEW_UNVERIFIED"), 1)
        self.assertEqual(events.count("REVIEW_SUBMITTED"), 1)

    def test_failure_same_history_and_unknown_request_not_created(self):
        self.start()
        with self.assertRaises(ValueError):
            self.call("register_agent", assignmentId="PM-INITIAL", workerId="worker123")
        row = self.events()[-1]
        self.assertEqual(row["event"], "TOOL_FAILED")
        self.assertEqual(row["tool"], "RegisterAgent")
        self.assertEqual(row["message"], "No dispatch reservation")
        self.assertEqual(row["data"]["input"]["assignmentId"], "PM-INITIAL")
        with self.assertRaises(OSError):
            self.engine.run("register_agent", {"requestId": "UNKNOWN", "assignmentId": "X", "workerId": "Y"})
        self.assertFalse(self.store.request_dir("UNKNOWN").exists())

    def test_logging_failure_warns_without_changing_tool_success(self):
        self.start()
        stderr = io.StringIO()
        with patch("history_recorder.previous_sequence", side_effect=OSError("disk unavailable")):
            with redirect_stderr(stderr):
                output = self.call("record_intake", decision={"number": 1})
        self.assertEqual(output["status"], "ok")
        self.assertIn("disk unavailable", stderr.getvalue())
        self.assertEqual(len(self.events()), 1)
        self.assertEqual(self.call("get_next_action", hostFreeSlots=3)["status"], "ok")
        self.assertEqual(self.events()[-1]["sequence"], 2)

    def test_existing_request_starts_history_on_next_meaningful_action(self):
        self.start()
        self.path.unlink()
        self.call("get_status")
        self.assertFalse(self.path.exists())
        self.call("record_intake", decision={"number": 1})
        self.assertEqual(self.events()[0]["sequence"], 1)
        self.assertEqual(self.events()[0]["event"], "INTAKE_RECORDED")

    def test_concurrent_writers_get_unique_ordered_sequences(self):
        self.start()
        def write(i):
            return Engine(self.fixture.root).run("record_intake", {
                "requestId": self.request, "decision": {"number": i}})
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
            list(pool.map(write, range(12)))
        rows = self.events()
        self.assertEqual([r["sequence"] for r in rows], list(range(1, 14)))
        self.assertEqual({r["data"]["input"]["decision"]["number"] for r in rows[1:]}, set(range(12)))

    def test_long_record_and_interrupted_tail(self):
        self.start()
        self.call("record_intake", summary="long" * 10000)
        before = self.path.read_bytes()
        with self.path.open("ab") as stream:
            stream.write(b'{"sequence":3,"event":')
        stderr = io.StringIO()
        with redirect_stderr(stderr):
            self.call("record_intake", summary="next")
        raw = self.path.read_bytes()
        self.assertTrue(raw.startswith(before + b'{"sequence":3,"event":\n'))
        self.assertEqual(json.loads(raw.splitlines()[-1])["sequence"], 3)
        self.assertIn("invalid history line", stderr.getvalue())

    def test_requests_have_independent_sequences(self):
        self.start()
        self.engine.run("start_request", {"requestId": "OTHER", "request": "Other",
                                          "projectRoot": str(self.fixture.project)})
        other = self.store.request_dir("OTHER") / "History.jsonl"
        self.assertEqual(json.loads(other.read_text(encoding="utf-8"))["sequence"], 1)
        self.assertEqual(len(self.events()), 1)


if __name__ == "__main__":
    unittest.main()
