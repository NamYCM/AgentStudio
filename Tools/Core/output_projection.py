"""Agent-facing output contracts. Internal results are recorded before projection."""

from action_guides import action_guide

ACK_ONLY = {
    "register_agent", "update_assignment", "remove_assignment", "update_ticket",
    "update_ticket_dependencies", "accept_ticket", "set_workflow_state",
}
NOTIFICATIONS = {"create_message", "report_blocker", "request_assignment_change"}
RESULT_FIELDS = (
    "summary", "outputs", "changedFiles", "evidence", "limitations", "blockers",
    "verdict", "findings", "candidateRevision",
)


def present(value):
    return value is not None and value != "" and value != [] and value != {}


def select(data, fields):
    return {key: data[key] for key in fields if key in data and present(data[key])}


def next_action(output):
    action = output["action"]
    response = {"status": "ok", "action": action, "guidePath": action_guide(action)}
    fields = {
        "DISPATCH": ("dispatch", "afterBatch"),
        "HANDLE_EVENT": ("messageIds",),
        "ACCEPT_TICKET": ("ticketId",),
        "SCHEDULE_REVISION": ("ticketId",),
        "STOP": ("reason", "deferred"),
        "RECONCILE": ("reason",),
    }
    response.update(select(output, fields.get(action, ())))
    if action == "DISPATCH" and "afterBatch" in response:
        response["afterBatchGuidePath"] = action_guide(response["afterBatch"])
    if action == "STOP" and "reason" not in response:
        response["reason"] = "No eligible dispatch or active worker"
    return response


def result_entry(row):
    entry = select(row, ("id", "role", "state", "recordPath"))
    entry.update(select(row.get("result") or {}, RESULT_FIELDS))
    return entry


def group_results(rows):
    # Follow the actual revision chain created by ScheduleRevision:
    # rejected reviewer -> correction -> independent re-review whose inputs
    # name the correction. Never hide a failure solely because a later peer
    # with the same role passed some other review.
    resolved = set()
    for i in range(len(rows) - 1, 1, -1):
        row, correction, rejected = rows[i], rows[i - 1], rows[i - 2]
        verdict = (row.get("result") or {}).get("verdict")
        if (row["review"] and row["state"] != "superseded"
                and (verdict == "PASS" or row["id"] in resolved)
                and correction["state"] == "completed" and not correction["review"]
                and correction["id"] in row.get("inputs", [])
                and rejected["review"] and rejected["state"] != "superseded"
                and (rejected.get("result") or {}).get("verdict") == "REJECT"
                and (row["role"], row["task"]) == (rejected["role"], rejected["task"])):
            resolved.add(rejected["id"])
    groups = {}
    for row in rows:
        if row["state"] == "superseded" or row["id"] in resolved:
            continue
        saved = row.get("result") or {}
        if row["review"] and saved:
            key = "reviews"
        elif saved:
            key = "deliverables"
        elif row["state"] != "completed":
            key = "unresolvedAssignments"
        else:
            continue
        entry = result_entry(row)
        groups.setdefault(key, []).append(entry)
    return groups


def final_report(output):
    req = output["request"]
    response = {"status": "ok", "requestId": req["id"], "state": req["state"]}
    response.update(select(output, ("recordPath",)))
    response.update(select(req, ("specPath", "merge", "stateReason")))
    by_id = {(row["ticketId"], row["id"]): row for row in output["results"]}
    tickets = []
    for ticket in output["tickets"]:
        row = select(ticket, ("id", "title", "state", "documentPath", "acceptanceEvidence", "stateReason"))
        if ticket["state"] != "accepted":
            row.update(select(ticket, ("blockedBy",)))
            if ticket.get("reviewFailureCount"):
                row["reviewFailureCount"] = ticket["reviewFailureCount"]
        rows = [by_id[(ticket["id"], aid)] for aid in ticket["assignmentOrder"]
                if (ticket["id"], aid) in by_id]
        row.update(group_results(rows))
        tickets.append(row)
    if tickets:
        response["tickets"] = tickets
    # Request-level helpers are not tickets but may carry material handoffs.
    helpers = group_results([row for row in output["results"] if row["ticketId"] is None])
    if helpers:
        response["requestLevel"] = helpers
    return response


def public_output(action, data, output):
    """Return only caller-needed fields; never mutate the internal result."""
    if output.get("status") != "ok":
        return output
    if action in ACK_ONLY:
        return {"status": "ok"}
    if action in NOTIFICATIONS:
        return {"status": "ok", "message": output["message"]}
    if action == "get_reply_message":
        return {"status": "ok", "message": output["message"],
                **select(output, ("recipient",))}
    if action == "get_spawn_sub_agent_message":
        return {"status": "ok", **select(output, ("name", "model", "reasoningEffort",
                                                   "freshContext", "message"))}
    if action == "get_next_action":
        return next_action(output)
    if action == "get_message":
        if data.get("handled"):
            return {"status": "ok"}
        msg = output["message"]
        compact = select(msg, ("senderAssignmentId", "targetRole", "type", "content",
                               "recommendation", "replyTo", "state"))
        # False is the default; a true flag signals dependent work is paused.
        if msg.get("blocking"):
            compact["blocking"] = True
        return {"status": "ok", "message": compact}
    if action == "build_final_report":
        return final_report(output)
    return output
