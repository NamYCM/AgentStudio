"""Agent-facing output contracts. Internal results are recorded before projection."""

import json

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


# The CLI is the agent-facing boundary. Keep public_output's structured
# projection for Python callers and audit tests; render it only once here.
DONE = "Done, execute the next step of the guide."
NEXT = "Execute Tools/Orchestrator/GetNextAction.md."
REPLY_NEXT = NEXT + " Include actual deferred owner-message IDs if applicable."
GET_MESSAGE = "Tools/AllRole/GetMessage.md"
GET_REPLY = "Tools/Orchestrator/GetReplyMessage.md"
REGISTER = "Tools/Orchestrator/RegisterAgent.md"
RECONCILE = "Tools/ActionGuide/Orchestrator/Reconcile.md"


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def instruction(text):
    return {"NextAction": text}


def error_instruction(operation, error):
    return instruction("Resolve the " + operation + " error before retrying: " + str(error))


def agent_output(operation, data, output):
    """Render only the action and its caller-needed inputs."""
    if output.get("status") != "ok":
        return error_instruction(operation, output.get("message", "Unknown error"))

    if operation == "get_setup_guide_if_necessary":
        if output["action"] == "READY":
            return instruction(DONE)
        return instruction(output["guide"] + "\nAfter repairs, rerun Tools/GetSetupGuideIfNecessary.md unless instructed to stop.")
    if operation == "save_setup":
        text = "Core setup " + output["setupStatus"] + ". Execute the next step of the guide."
        if data.get("section") == "finalization":
            text += " Setup record: " + compact(output["recordPath"]) + "; revision: " + compact(output["revision"]) + "."
        return instruction(text)

    if operation == "get_next_action":
        action = output["action"]
        if action == "END_TURN":
            return instruction("End the current turn immediately without waiting or polling. Do not mark the request complete.")
        text = "Execute " + output["guidePath"]
        if action == "DISPATCH":
            text += " for assignment IDs " + compact(output["dispatch"]) + " in order. If facts remain unchanged after the batch, execute " + output["afterBatchGuidePath"] + "; otherwise execute " + NEXT.removeprefix("Execute ")
        elif action == "HANDLE_EVENT":
            text += " for message IDs " + compact(output["messageIds"]) + "."
        elif action in ("ACCEPT_TICKET", "SCHEDULE_REVISION"):
            text += " for ticket " + compact(output["ticketId"]) + "."
        else:
            text += "."
        if output.get("reason"):
            text += " Reason: " + output["reason"] + "."
        if output.get("deferred"):
            text += " Deferred assignments: " + compact(output["deferred"]) + "."
        return instruction(text)

    if operation in {"start_request", "accept_work_plan", "accept_ticket", "schedule_revision"}:
        return instruction(NEXT)
    if operation == "record_merge":
        return instruction("Execute " + action_guide("COMPLETE") + ".")
    if operation == "record_intake":
        answer = data.get("answerAwaitingDelivery")
        if isinstance(answer, dict) and answer.get("messageId") and answer.get("content") is not None:
            return instruction("Execute " + GET_REPLY + " with " + compact({
                "requestId": data["requestId"], "messageId": answer["messageId"],
                "content": answer["content"]}) + ".")
        if "outstandingQuestion" in data and data["outstandingQuestion"] is None and "answerAwaitingDelivery" in data and data["answerAwaitingDelivery"] is None:
            return instruction(REPLY_NEXT)
        return instruction(DONE)
    if operation == "get_spawn_sub_agent_message":
        return instruction("Spawn an isolated native worker using these exact parameters:\n" +
                           compact(select(output, ("name", "model", "reasoningEffort", "freshContext", "message"))) +
                           "\nAfter successful spawn, execute " + REGISTER +
                           " for assignment " + compact(data["assignmentId"]) + " with the actual worker ID and observed settings. If spawn is uncertain or fails, execute " + RECONCILE + " instead.")
    if operation == "get_reply_message":
        if not output.get("recipient"):
            return instruction("Execute " + RECONCILE + " to recover the original worker before sending the saved reply " + compact(output["message"]) + ".")
        reply_id = output["message"].split(" | ", 1)[1]
        mark = {"requestId": data["requestId"], "messageId": data["messageId"],
                "handled": True, "deliveredReplyId": reply_id}
        return instruction("Send " + compact(output["message"]) + " to existing native worker " +
                           compact(output["recipient"]) + ". Verify delivery. After verified delivery, execute " +
                           GET_MESSAGE + " with " + compact(mark) +
                           ". If delivery is uncertain or fails, execute " + RECONCILE + " before marking handled or retrying.")
    if operation == "get_message":
        if data.get("handled"):
            return instruction(REPLY_NEXT if data.get("deliveredReplyId") else DONE)
        msg = output["message"]
        if msg.get("state") == "handled":
            return instruction("Use this handled message as recorded context; continue the invoking guide: " + compact(msg))
        if msg.get("type") == "REPLY" and msg.get("targetRole") != "studio.orchestrator":
            return instruction("If you are the addressed worker, apply this reply, then execute " + GET_MESSAGE +
                               " with " + compact({"requestId": data["requestId"], "messageId": data["messageId"], "handled": True}) +
                               ". Continue the assignment; otherwise use it only as recorded context. Reply: " + compact(msg))
        return instruction("Handle this message using the invoking guide: " + compact(msg))

    if operation in NOTIFICATIONS:
        text = "Send " + compact(output["message"]) + " to the parent/controller using native messaging."
        if operation == "report_blocker":
            text += " Pause dependent work, preserve the checkpoint and continue independent work if available."
        elif operation == "request_assignment_change":
            text += " Pause affected work until PM reconciles."
        return instruction(text + " Continue the invoking guide.")
    if operation in {"submit_result", "submit_review"}:
        return instruction("Return " + compact(output["message"]) + " as the native final response.")
    if operation == "submit_work_plan":
        return instruction("Insert relative Markdown links to these saved records in the handoff/tickets: " +
                           compact(select(output, ("recordPath", "ticketRecords"))) +
                           ". Then return " + compact(output["message"]) + " as the native final response.")
    if operation == "get_assignment":
        task = dict(output["assignment"])
        task.pop("id", None)  # already supplied by the caller
        context = {"assignment": task, **select(output, ("request", "references", "specPath", "ticket", "priorResults"))}
        guide = output.get("guidePath")
        text = "Execute " + guide if guide else "Execute the assigned role workflow"
        return instruction(text + " using this assignment context: " + compact(context) +
                           ". Use the saved checkpoint if present. Continue the invoking worker procedure afterward.")
    if operation == "build_final_report":
        return instruction("Report delivered behavior, artifact links, acceptance evidence, limitations, blockers and next action/owner. Distinguish authored work from independently accepted work. Report playable integrated outcomes for milestones and request decisions only for reserved matters. Use this report: " +
                           compact({k: v for k, v in output.items() if k != "status"}) + ".")
    if operation == "get_status":
        return instruction("Use these recorded requests to continue the invoking status/recovery procedure; verify live state separately: " + compact(output["requests"]))
    if operation == "list_locks":
        return instruction("Inspect these locks and verify owner liveness before removal: " + compact(output["locks"]))
    if operation == "get_assignment_recovery":
        return instruction("Reconcile this worker's actual liveness and pending operations before reuse or replacement: " +
                           compact(select(output, ("state", "workerId", "sessionId", "checkpoint", "attempts"))))
    if operation == "recover_assignment":
        return instruction(DONE)
    if operation in {"create_helper_assignment", "insert_assignment"}:
        return instruction("Done. Use assignment ID " + compact(output["assignmentId"]) +
                           "; execute the next step of the guide.")
    if operation in ACK_ONLY or operation == "save_checkpoint":
        return instruction(DONE)
    # All common CLI operations are explicitly covered above. Fail closed
    # instead of silently exposing a newly added internal record.
    raise ValueError("Missing agent-facing instruction for " + operation)
