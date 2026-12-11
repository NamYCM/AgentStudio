"""Deterministic dispatch decisions from an AgentStudio state snapshot."""


def _object(value, label):
    if not isinstance(value, dict):
        raise ValueError(f"Expected object: {label}")
    return value


def _string(value, label):
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise ValueError(f"Invalid {label}")
    return value


def _array(value, label):
    if not isinstance(value, list):
        raise ValueError(f"Expected array: {label}")
    return value


def _unique(values, message):
    if len(set(values)) != len(values):
        raise ValueError(message)
    return values


def _strings(value, label):
    return _unique([_string(item, label) for item in _array(value, label)],
                   f"Duplicate {label}")


def _boolean(value, label):
    if type(value) is not bool:
        raise ValueError(f"Expected boolean: {label}")
    return value


def plan_dispatch(snapshot, *, include_after_batch=True):
    """Return an action and ordered batch without mutating the input."""
    snapshot = _object(snapshot, "snapshot")
    free = snapshot.get("hostFreeSlots")
    if type(free) is not int or free < 0:
        raise ValueError("hostFreeSlots must be a nonnegative integer")

    active = []
    for worker in _array(snapshot.get("activeWorkers"), "activeWorkers"):
        worker = _object(worker, "active worker")
        active.append({
            "id": _string(worker.get("id"), "worker id"),
            "ticketId": _string(worker.get("ticketId"), "active ticketId"),
        })
    _unique([worker["id"] for worker in active], "Duplicate active worker ID")
    accepted = set(_strings(snapshot.get("acceptedTickets"), "acceptedTickets"))
    events = _strings(snapshot.get("pendingEvents"), "pendingEvents")
    local_work = _boolean(snapshot.get("controllerActionPending"), "controllerActionPending")
    owner = _boolean(snapshot.get("ownerQuestionPending"), "ownerQuestionPending")
    host_failure = _boolean(snapshot.get("hostFailure"), "hostFailure")
    candidates = []
    for candidate in _array(snapshot.get("candidates"), "candidates"):
        candidate = _object(candidate, "candidate")
        candidates.append({
            "id": _string(candidate.get("id"), "assignment id"),
            "ticketId": _string(candidate.get("ticketId"), "candidate ticketId"),
            "blockedBy": _strings(candidate.get("blockedBy"), "blockedBy"),
            "authorized": _boolean(candidate.get("authorized"), "authorized"),
            "inputsReady": _boolean(candidate.get("inputsReady"), "inputsReady"),
        })
    _unique([c["id"] for c in candidates], "Duplicate candidate ID")
    _unique([c["ticketId"] for c in candidates], "Supply only the current role per ticket")

    slots = max(0, min(3 - len(active), free))
    if host_failure:
        return {"action": "RECONCILE", "reason": "Explicit unresolved host failure",
                "dispatch": [], "slots": slots}
    if events or local_work:
        return {"action": "HANDLE_EVENT", "dispatch": [], "slots": slots, "events": events}

    occupied_tickets = {w["ticketId"] for w in active}
    dispatch, deferred = [], []
    for candidate in candidates:
        ticket = candidate["ticketId"]
        reason = None
        if not candidate["authorized"]:
            reason = "not authorized"
        elif ticket in occupied_tickets:
            reason = "active or selected worker on ticket"
        elif ticket in accepted:
            reason = "already accepted"
        elif not accepted.issuperset(candidate["blockedBy"]):
            reason = "unaccepted prerequisite"
        elif not candidate["inputsReady"]:
            reason = "role inputs unavailable"
        elif len(dispatch) >= slots:
            reason = "capacity"
        if reason:
            deferred.append({"id": candidate["id"], "reason": reason})
            continue
        dispatch.append(candidate["id"])
        occupied_tickets.add(ticket)

    idle = snapshot.get("idleAction", "WAIT")
    if idle not in ("WAIT", "END_TURN"):
        raise ValueError("Invalid idleAction")
    if dispatch:
        result = {"action": "DISPATCH", "dispatch": dispatch,
                  "slots": slots, "deferred": deferred}
        # Legacy standalone diagnostics retain their original output contract.
        # Production replans after registration instead of predicting a continuation.
        if include_after_batch:
            result["afterBatch"] = "ASK_OWNER" if owner else idle
        return result
    action = "ASK_OWNER" if owner else idle if active else "STOP"
    return {"action": action, "dispatch": dispatch, "slots": slots, "deferred": deferred}
