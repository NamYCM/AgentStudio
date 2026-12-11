"""Best-effort per-request interaction history; never a workflow dependency."""
import json
import os
import sys

from json_store import now, read
from role_registry import ROLES

ORCHESTRATOR = "studio.orchestrator"
PM = "production.project-manager"
SHORT = {key: name for key, (name, _) in ROLES.items()}
SHORT.update({PM: "PM", "design.game-design": "GD"})
MESSAGE_TOOLS = {"create_message", "get_reply_message", "report_blocker", "request_assignment_change"}
PM_TOOLS = {"insert_assignment", "update_assignment", "remove_assignment",
            "update_ticket_dependencies", "update_ticket"}
WORKER_TOOLS = {"submit_result", "submit_review", "save_checkpoint"} | MESSAGE_TOOLS
CONTROLLER_TOOLS = {
    "get_next_action", "get_spawn_sub_agent_message", "register_agent", "accept_work_plan",
    "accept_ticket", "schedule_revision", "recover_assignment", "create_helper_assignment",
    "set_workflow_state", "record_merge",
}
EVENTS = {
    "start_request": "REQUEST_RECEIVED", "get_next_action": "NEXT_ACTION",
    "get_spawn_sub_agent_message": "SPAWN_MESSAGE_GENERATED", "register_agent": "AGENT_REGISTERED",
    "record_intake": "INTAKE_RECORDED", "submit_work_plan": "PLAN_SUBMITTED",
    "accept_work_plan": "PLAN_ACCEPTED", "submit_result": "RESULT_SUBMITTED",
    "submit_review": "REVIEW_SUBMITTED", "get_message": "MESSAGE_HANDLED",
    "save_checkpoint": "CHECKPOINT_SAVED", "insert_assignment": "ASSIGNMENT_INSERTED",
    "update_assignment": "ASSIGNMENT_UPDATED", "remove_assignment": "ASSIGNMENT_REMOVED",
    "update_ticket_dependencies": "DEPENDENCIES_UPDATED", "update_ticket": "TICKET_UPDATED",
    "schedule_revision": "REVISION_SCHEDULED", "accept_ticket": "TICKET_ACCEPTED",
    "recover_assignment": "ASSIGNMENT_RECOVERED", "create_helper_assignment": "HELPER_CREATED",
    "set_workflow_state": "WORKFLOW_STATE_CHANGED", "record_merge": "MERGE_RECORDED",
}
TOOL_NAMES = {key: "".join(part.capitalize() for part in key.split("_"))
              for key in set(EVENTS) | MESSAGE_TOOLS}


def warn(exc):
    # stderr only; stdout remains the existing JSON protocol.
    try:
        print("Warning: workflow history not fully recorded: " + str(exc), file=sys.stderr)
    except Exception:
        pass


def identity(role=None, assignment=None, aid=None, worker=None):
    assignment = assignment or {}
    role = assignment.get("role") or role
    aid = assignment.get("id") or aid
    worker = assignment.get("workerId") or worker
    name = assignment.get("name")
    if name and role in ROLES:
        prefix = ROLES[role][0].replace("-", " ") + " "
        if name.startswith(prefix):
            name = name[len(prefix):]
    # Default individual names are assignment IDs; don't repeat the same value.
    if name == aid or name == worker:
        name = None
    parts = [("Role", SHORT.get(role, role or "Unknown")), ("Name", name),
             ("AssignmentId", aid), ("WorkerId", worker)]
    return "-".join(label + ":" + str(value).replace("\r", r"\r").replace("\n", r"\n")
                    for label, value in parts if value is not None and value != "")


def previous_sequence(stream):
    """Read from the tail, not the entire growing history. Return last valid sequence."""
    pos = stream.seek(0, os.SEEK_END)
    if not pos:
        return 0, False
    stream.seek(pos - 1)
    needs_newline = stream.read(1) != b"\n"
    suffix = b""
    while pos:
        count = min(pos, 8192)
        pos -= count
        stream.seek(pos)
        lines = (stream.read(count) + suffix).split(b"\n")
        suffix = lines[0] if pos else b""
        for line in reversed(lines[1:] if pos else lines):
            if not line.strip():
                continue
            try:
                seq = json.loads(line)["sequence"]
                if type(seq) is int and seq > 0:
                    return seq, needs_newline
            except (ValueError, KeyError, TypeError, UnicodeError):
                # A crash may leave an incomplete final line. Preserve it,
                # isolate it with a newline, and continue from the last valid event.
                warn("invalid history line; preserving it and continuing")
    return 0, needs_newline


class HistoryRecorder:
    def __init__(self, store):
        self.store = store

    def wanted(self, action, data):
        return (action in EVENTS or action in MESSAGE_TOOLS) and (
            action != "get_message" or bool(data.get("handled")))

    def assignment(self, request, aid):
        if not aid:
            return {}
        try:
            return read(self.store.find_assignment(request, aid))
        except (OSError, ValueError, KeyError, TypeError):
            return {}

    def participant(self, request, aid=None, role=None, worker=None):
        return identity(role, self.assignment(request, aid), aid, worker)

    def message_record(self, request, mid):
        return read(self.store.message(request, mid))

    def message_participants(self, request, msg):
        sender = self.participant(request, msg.get("senderAssignmentId"),
                                  ORCHESTRATOR if not msg.get("senderAssignmentId") else None)
        recipient_id = None
        if msg.get("replyTo"):
            original = self.message_record(request, msg["replyTo"])
            # Only infer an assignment if the reply is actually directed to its role.
            aid = original.get("senderAssignmentId")
            if self.assignment(request, aid).get("role") == msg.get("targetRole"):
                recipient_id = aid
        return sender, self.participant(request, recipient_id, msg.get("targetRole"))

    def record(self, action, data, output=None, error=None):
        """Called at tool boundary under request lock, or on a lock failure."""
        try:
            if not self.wanted(action, data):
                return
            request = data.get("requestId")
            if not request or not self.store.request(request).is_file():
                return
            event = self.build(action, data, output or {}, error)
            path = self.store.request_dir(request) / "History.jsonl"
            # Independent visible lock also covers failure recording outside the request lock.
            with self.store.lock(path, "history-append", timeout=0.5):
                with path.open("a+b") as stream:
                    seq, needs_newline = previous_sequence(stream)
                    event = {"sequence": seq + 1, "timestamp": now(), **event}
                    line = json.dumps(event, ensure_ascii=False, separators=(",", ":"),
                                      allow_nan=False).encode("utf-8") + b"\n"
                    stream.write((b"\n" if needs_newline else b"") + line)
                    stream.flush()
                    os.fsync(stream.fileno())
        except Exception as exc:
            warn(exc)

    def build(self, action, data, output, error):
        r = data["requestId"]
        aid = output.get("assignmentId") or data.get("assignmentId")
        controller = identity(ORCHESTRATOR)
        sender, recipient = controller, controller
        event = EVENTS.get(action, "MESSAGE_CREATED")
        message = None
        details = {"input": {k: v for k, v in data.items() if k != "requestId"}}
        if error is None:
            details["output"] = dict(output)
        if action == "start_request":
            sender, recipient = identity("User"), controller
            message = data.get("request")
        elif action in {"get_spawn_sub_agent_message", "register_agent", "recover_assignment",
                        "create_helper_assignment"}:
            recipient = self.participant(r, aid, data.get("role"), output.get("workerId"))
            message = output.get("message") if action == "get_spawn_sub_agent_message" else data.get("reason")
        elif action == "submit_work_plan":
            sender, recipient = self.participant(r, "PM-INITIAL", PM), controller
            message = output.get("message")
        elif action in PM_TOOLS:
            sender, recipient = identity(PM), controller
            # The tools do not authenticate the actual caller or identify a PM helper.
            details["actorBasis"] = "workflow-role"
            message = data.get("task")
        elif action == "record_intake":
            sender, recipient = identity("PM/Orchestrator"), controller
            details["actorBasis"] = "ambiguous-shared-tool"
            message = data.get("decision", data.get("answerAwaitingDelivery",
                                                    data.get("outstandingQuestion", data.get("summary"))))
        elif action in WORKER_TOOLS:
            sender = self.participant(r, data.get("assignmentId"),
                                      ORCHESTRATOR if action in MESSAGE_TOOLS and not data.get("assignmentId") else None)
            recipient = controller
            message = output.get("message")
        if action in MESSAGE_TOOLS and error is None:
            msg = self.message_record(r, output["messageId"])
            event = msg["type"]
            sender, recipient = self.message_participants(r, msg)
            message = msg["content"]
            details["notification"] = output.get("message")
            details["messageId"] = msg["id"]
            details["delivery"] = "prepared"
        elif action in MESSAGE_TOOLS:
            message = data.get("content")
            recipient = self.participant(r, role=data.get("targetRole") or ORCHESTRATOR)
            if action == "get_reply_message" and data.get("messageId"):
                try:
                    original = self.message_record(r, data["messageId"])
                    recipient = self.participant(r, original.get("senderAssignmentId"),
                                                 data.get("targetRole"))
                except (OSError, ValueError, KeyError, TypeError):
                    pass
        if action == "get_message" and error is None:
            msg = output["message"]
            sender, recipient = self.message_participants(r, msg)
            message = msg["content"]
            details["messageId"] = msg["id"]
            details["delivery"] = "marked-handled"
            details["actorBasis"] = "recorded-message-participants"
        if action == "get_spawn_sub_agent_message" and error is None:
            details["delivery"] = "prepared"
        if action == "register_agent" and error is None:
            details["delivery"] = "worker-registered"
        if action in {"submit_result", "submit_review", "submit_work_plan"} and error is None:
            details["delivery"] = "result-recorded"
        if action == "get_next_action" and error is None:
            message = output.get("action")
        if action == "accept_work_plan":
            recipient = self.participant(r, "PM-INITIAL", PM)
        if error is not None:
            event, message = "TOOL_FAILED", str(error)
            details["errorType"] = type(error).__name__
        if error is None and isinstance(message, str) and details["output"].get("message") == message:
            details["output"].pop("message")  # already preserved verbatim above
        return {"event": event, "tool": TOOL_NAMES[action], "requestId": r,
                "from": sender, "to": recipient, "message": message, "data": details}
