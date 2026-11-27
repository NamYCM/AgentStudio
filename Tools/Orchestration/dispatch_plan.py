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


def plan_dispatch(snapshot):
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
            "resources": _strings(worker.get("resources"), "active resources"),
        })
    _unique([worker["id"] for worker in active], "Duplicate active worker ID")
    accepted = set(_strings(snapshot.get("acceptedTickets"), "acceptedTickets"))
    events = _strings(snapshot.get("pendingEvents"), "pendingEvents")
    local_work = _boolean(snapshot.get("controllerActionPending"), "controllerActionPending")
    owner = _boolean(snapshot.get("ownerQuestionPending"), "ownerQuestionPending")
    uncertain = _boolean(snapshot.get("ownershipUncertain"), "ownershipUncertain")
    candidates = []
    for candidate in _array(snapshot.get("candidates"), "candidates"):
        candidate = _object(candidate, "candidate")
        candidates.append({
            "id": _string(candidate.get("id"), "assignment id"),
            "ticketId": _string(candidate.get("ticketId"), "candidate ticketId"),
            "blockedBy": _strings(candidate.get("blockedBy"), "blockedBy"),
            "resources": _strings(candidate.get("resources"), "candidate resources"),
            "authorized": _boolean(candidate.get("authorized"), "authorized"),
            "inputsReady": _boolean(candidate.get("inputsReady"), "inputsReady"),
        })
    _unique([c["id"] for c in candidates], "Duplicate candidate ID")
    _unique([c["ticketId"] for c in candidates], "Supply only the current role per ticket")

    slots = max(0, min(3 - len(active), free))
    if uncertain:
        return {"action": "RECONCILE", "reason": "Explicit unresolved ownership or host failure",
                "dispatch": [], "slots": slots}
    occupied_resources = set()
    for worker in active:
        conflicts = occupied_resources.intersection(worker["resources"])
        if conflicts:
            reason = "Multiple active owners of " + ", ".join(sorted(conflicts))
            return {"action": "RECONCILE", "reason": reason, "dispatch": [], "slots": slots}
        occupied_resources.update(worker["resources"])

    if events or local_work:
        return {"action": "HANDLE_EVENT", "dispatch": [], "slots": slots, "events": events}

    occupied_tickets = {w["ticketId"] for w in active}
    dispatch, deferred = [], []
    for candidate in candidates:
        ticket = candidate["ticketId"]
        resources = candidate["resources"]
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
        elif occupied_resources.intersection(resources):
            reason = "exclusive resource conflict"
        elif len(dispatch) >= slots:
            reason = "capacity"
        if reason:
            deferred.append({"id": candidate["id"], "reason": reason})
            continue
        dispatch.append(candidate["id"])
        occupied_tickets.add(ticket)
        occupied_resources.update(resources)

    after_batch = "ASK_OWNER" if owner else "YIELD" if active or dispatch else "STOP"
    if dispatch:
        return {"action": "DISPATCH", "dispatch": dispatch, "afterBatch": after_batch,
                "slots": slots, "deferred": deferred}
    return {"action": after_batch, "dispatch": dispatch, "slots": slots, "deferred": deferred}
