"""Code-driven orchestration. Host actions and qualitative judgments remain external."""
from pathlib import Path
import json
import sys
from json_store import Store, identifier, new_id, now, read
from role_registry import ROLES, role_id
from action_guides import assignment_guide
from history_recorder import HistoryRecorder
from output_projection import public_output
from setup_record import TIERS, save_setup, readiness, is_codex_host

STUDIO = Path(__file__).resolve().parents[2]


sys.path.insert(0, str(STUDIO / "Tools" / "Orchestration"))
from dispatch_plan import plan_dispatch

ACTIVE = {"reserved", "working", "waiting"}
DONE = {"completed", "superseded"}


def need(data, field):
    value = data.get(field)
    if value is None or value == "":
        raise ValueError("Required: " + field)
    return value


def result(**kwargs):
    return {"status": "ok", **kwargs}


def notification(kind, key):
    return kind + " | " + key


class Engine:
    def __init__(self, document_root):
        self.store = Store(document_root)
        self.history = HistoryRecorder(self.store)

    def run(self, action, data):
        method = getattr(self, action)
        if action in {"get_setup_guide_if_necessary", "save_setup"}:
            return method(data)
        if action in {"get_status", "list_locks"}:
            return method(data)
        request = identifier(need(data, "requestId"))
        entered = False
        try:
            with self.store.operation(request, action, data.get("owner", "local-tool"),
                                      global_lock=action in {"get_next_action", "get_spawn_sub_agent_message",
                                                             "register_agent", "recover_assignment"}):
                entered = True
                try:
                    if action != "start_request":
                        read(self.store.request(request))
                    output = method(data)
                except Exception as exc:
                    self.history.record(action, data, error=exc)
                    raise
                self.history.record(action, data, output=output)
                return public_output(action, data, output)
        except Exception as exc:
            if not entered:
                self.history.record(action, data, error=exc)
            raise

    def save(self, path, record):
        record["updatedAtUtc"] = now()
        self.store.write(path, record, "workflow-update")

    def save_setup(self, d):
        return save_setup(self.store, d, STUDIO)

    def get_setup_guide_if_necessary(self, d):
        project = Path(need(d, "projectRoot")).resolve()
        return result(**readiness(self.store, STUDIO, project, bool(d.get("hostControlsChanged"))))

    def start_request(self, d):
        r = d["requestId"]
        p = self.store.request(r)
        if p.exists():
            raise ValueError("Request already exists; resume explicitly")
        record = {"id": r, "request": need(d, "request"), "projectRoot": str(Path(need(d, "projectRoot")).resolve()),
                  "references": d.get("references", []), "state": "intake", "merge": None, "createdAtUtc": now()}
        pm = self.assignment_record("PM-INITIAL", "production.project-manager", "Perform PM intake", None, d)
        self.save(self.store.assignment(r, None, pm["id"]), pm)
        self.save(self.store.intake(r), {"stage": "initial", "decisions": [], "confirmed": False,
                                         "testingSeams": None, "ticketBreakdown": None, "planReady": False})
        self.save(p, record)
        return result(requestId=r, recordPath=str(p))

    def assignment_record(self, aid, role, task, ticket, d):
        tier = d.get("tier", "Medium")
        if tier not in TIERS:
            raise ValueError("Invalid tier")
        return {"id": identifier(aid), "ticketId": ticket, "role": role_id(role),
                "task": task, "tier": tier, "tierReason": d.get("tierReason"),
                "review": bool(d.get("review", role_id(role) == "qa")),
                "inputs": d.get("inputs", []), "expectedOutput": d.get("expectedOutput"),
                "state": "pending", "workerId": None, "attempts": []}

    def record_intake(self, d):
        p = self.store.intake(d["requestId"])
        v = read(p)
        for field in ("stage", "confirmed", "testingSeams", "ticketBreakdown", "outstandingQuestion",
                      "answerAwaitingDelivery", "summary", "delegatedAuthority", "planReady"):
            if field in d:
                v[field] = d[field]
        if "decision" in d:
            v["decisions"].append(d["decision"])
        self.save(p, v)
        return result(recordPath=str(p))

    def validate_graph(self, tickets):
        graph = {t["id"]: t.get("blockedBy", []) for t in tickets}
        if len(graph) != len(tickets):
            raise ValueError("Duplicate ticket ID")
        visiting, visited = set(), set()
        def visit(key):
            if key in visiting:
                raise ValueError("Ticket dependency cycle: " + key)
            if key in visited:
                return
            if key not in graph:
                raise ValueError("Unknown prerequisite: " + key)
            visiting.add(key)
            for dep in graph[key]:
                visit(dep)
            visiting.remove(key)
            visited.add(key)
        for key in graph:
            visit(key)

    def submit_work_plan(self, d):
        r = d["requestId"]
        request = read(self.store.request(r))
        intake = read(self.store.intake(r))
        if request["state"] != "intake":
            raise ValueError("Use assignment update tools after the initial plan is accepted")
        if not intake["confirmed"] or intake["testingSeams"] is None or intake["ticketBreakdown"] is None:
            raise ValueError("Record confirmed understanding and internal decisions first")
        tickets = need(d, "tickets")
        if not isinstance(tickets, list) or not tickets:
            raise ValueError("Plan requires tickets")
        self.validate_graph(tickets)
        prepared = []
        seen = set()
        spec_path = need(d, "specPath")
        handoff_path = need(d, "handoffPath")
        discipline = need(d, "disciplineAssessment")
        for item in tickets:
            tid = identifier(need(item, "id"))
            assignments = []
            for spec in need(item, "assignments"):
                aid = identifier(spec.get("id") or new_id("ASSIGN"))
                if aid in seen or aid == "PM-INITIAL":
                    raise ValueError("Duplicate assignment ID")
                seen.add(aid)
                assignments.append(self.assignment_record(aid, need(spec, "role"), need(spec, "task"), tid, spec))
            if not assignments:
                raise ValueError("Empty assignment list")
            if not any(a["review"] for a in assignments):
                raise ValueError("Ticket requires an independent review")
            ticket = {"id": tid, "title": need(item, "title"), "blockedBy": item.get("blockedBy", []),
                      "accountableRole": role_id(need(item, "accountableRole")),
                      "criteria": need(item, "criteria"), "documentPath": need(item, "documentPath"),
                      "assignmentOrder": [a["id"] for a in assignments], "state": "pending",
                      "reviewFailureCount": 0, "integrationOwner": item.get("integrationOwner")}
            prepared.append((ticket, assignments))
        # Prepare children before publishing the plan-ready marker. Retrying a
        # failed initial plan may replace only unpublished plan records.
        # Reset publication marker before replacing an unaccepted plan. Only the
        # listed ticket/assignment IDs are authoritative; keep prior draft files.
        intake["planReady"] = False
        self.save(self.store.intake(r), intake)
        for ticket, assignments in prepared:
            for a in assignments:
                self.save(self.store.assignment(r, ticket["id"], a["id"]), a)
            self.save(self.store.ticket(r, ticket["id"]), ticket)
        request["specPath"] = spec_path
        request["handoffPath"] = handoff_path
        request["disciplineAssessment"] = discipline
        request["ticketIds"] = [t["id"] for t, _ in prepared]
        self.save(self.store.request(r), request)
        intake["planReady"] = True
        self.save(self.store.intake(r), intake)
        return result(message=notification("PLAN_SUBMITTED", r), recordPath=str(self.store.request(r)),
                      ticketRecords={t["id"]: str(self.store.ticket(r, t["id"])) for t, _ in prepared})

    def accept_work_plan(self, d):
        r = d["requestId"]
        intake = read(self.store.intake(r))
        if not intake.get("planReady"):
            raise ValueError("No submitted plan")
        req = read(self.store.request(r))
        pm_path = self.store.assignment(r, None, "PM-INITIAL")
        pm = read(pm_path)
        pm["state"] = "completed"
        self.save(pm_path, pm)
        req["state"] = "delivery"
        intake["stage"] = "complete"
        self.save(self.store.intake(r), intake)
        self.save(self.store.request(r), req)
        return result(action="GET_NEXT_ACTION")

    def ticket_rows(self, r):
        req = read(self.store.request(r))
        return [read(self.store.ticket(r, tid)) for tid in req.get("ticketIds", [])]

    def current(self, r, ticket):
        for aid in ticket["assignmentOrder"]:
            a = read(self.store.assignment(r, ticket["id"], aid))
            if a["state"] not in DONE:
                return a
        return None

    def active(self):
        return [a for p in self.store.all_assignments() if (a := read(p))["state"] in ACTIVE]

    def get_next_action(self, d):
        r = d["requestId"]
        req = read(self.store.request(r))
        intake = read(self.store.intake(r))
        if d.get("hostFailure"):
            return result(action="RECONCILE", reason="Explicit unresolved host failure")
        if req["state"] == "done":
            return result(action="COMPLETE")
        if req["state"] == "cancelled":
            return result(action="STOP", reason="Request cancelled")
        if req["state"] == "paused":
            return result(action="STOP", reason="Owner pause")
        received = set(d.get("eventMessageIds", []))
        pending = [m for p in sorted((self.store.request_dir(r) / "Messages").glob("*.json"))
                   if (m := read(p)).get("state") == "pending" and (m.get("targetRole") == "studio.orchestrator" or m["id"] in received)]
        # An already-relayed owner question stays pending until its answer arrives.
        presented = set(d.get("deferredOwnerMessageIds", []))
        if presented and not intake.get("outstandingQuestion"):
            raise ValueError("Deferred owner messages require a recorded outstanding question")
        pending = [m for m in pending if m["id"] not in presented]
        if pending:
            return result(action="HANDLE_EVENT", messageIds=[m["id"] for m in pending])
        owner_already_presented = bool(presented and intake.get("outstandingQuestion"))
        if intake.get("planReady") and req["state"] == "intake":
            return result(action="ACCEPT_PLAN")
        tickets = self.ticket_rows(r)
        accepted = [t["id"] for t in tickets if t["state"] == "accepted"]
        candidates = []
        if req["state"] == "intake":
            pm = read(self.store.assignment(r, None, "PM-INITIAL"))
            if pm["state"] == "pending":
                candidates.append({"id": pm["id"], "ticketId": "INTAKE", "blockedBy": [],
                                   "authorized": True, "inputsReady": True})
        else:
            for t in tickets:
                if t["state"] == "revision_required":
                    return result(action="SCHEDULE_REVISION", ticketId=t["id"])
                if t["state"] not in {"pending", "in_progress"}:
                    continue
                a = self.current(r, t)
                if a is None:
                    return result(action="ACCEPT_TICKET", ticketId=t["id"])
                if a["state"] == "pending":
                    candidates.append({"id": a["id"], "ticketId": t["id"], "blockedBy": t["blockedBy"],
                                       "authorized": True, "inputsReady": True})
            # Reconciliation and merge helpers are request-level assignments.
            for p in sorted((self.store.request_dir(r) / "Assignments").glob("*.json")):
                a = read(p)
                if a["state"] == "pending" and a["id"] != "PM-INITIAL":
                    candidates.append({"id": a["id"], "ticketId": a["id"], "blockedBy": [],
                                       "authorized": True, "inputsReady": True})
            if tickets and len(accepted) == len(tickets) and not candidates:
                if not any(a["state"] in ACTIVE for a in self.local_assignments(r)):
                    return result(action="MERGE" if not req.get("merge") else "COMPLETE")
        local = [a for a in self.local_assignments(r) if a["state"] in ACTIVE]
        active = self.active()
        observed = d.get("hostActiveWorkerIds", [])
        known = {a["workerId"] for a in active if a.get("workerId")}
        extra = [x for x in observed if x not in known]
        workers = [{"id": a["id"] + ":" + str(i), "ticketId": a["ticketId"] or a["id"]}
                   for i, a in enumerate(local)]
        # Other-request workers count toward capacity but cannot occupy a local ticket.
        workers += [{"id": "other:" + str(i), "ticketId": "other:" + str(i)}
                    for i in range(len(active) - len(local) + len(extra))]
        slots = need(d, "hostFreeSlots")
        setup = read(self.store.root / "Setup.json", {})
        wake = setup.get("codexEventWake", {})
        idle = "END_TURN" if (setup.get("status") == "complete" and
                              is_codex_host(setup.get("hostCapabilities", {}).get("host")) and
                              wake.get("state") == "verified" and wake.get("mode") == "native" and
                              not wake.get("needsVerification")) else "WAIT"
        decision = plan_dispatch({"idleAction": idle, "hostFreeSlots": slots, "activeWorkers": workers, "acceptedTickets": accepted,
                                  "candidates": candidates, "pendingEvents": [], "controllerActionPending": False,
                                  "ownerQuestionPending": not owner_already_presented and bool(
                                      intake.get("outstandingQuestion") or d.get("ownerQuestionPending")),
                                  "hostFailure": False}, include_after_batch=False)
        if decision["action"] == "STOP" and local:
            decision["action"] = idle
        if decision["action"] == idle and not local and not decision["dispatch"]:
            decision.update(action="STOP", reason="No local active worker; capacity or blocked dependencies")
        if decision["action"] == "STOP" and owner_already_presented:
            # No worker can wake us; the owner answer will start a new turn.
            decision["action"] = "END_TURN"
        return result(**decision)

    def local_assignments(self, r):
        return [read(p) for p in self.store.assignments(r)]

    def get_spawn_sub_agent_message(self, d):
        r = d["requestId"]
        p = self.store.find_assignment(r, need(d, "assignmentId"))
        a = read(p)
        if a["state"] != "pending":
            raise ValueError("Assignment must be pending; reconcile prior reservation first")
        req = read(self.store.request(r))
        if req["state"] not in {"intake", "delivery"}:
            raise ValueError("Request is not authorized for dispatch")
        if a["ticketId"]:
            t = read(self.store.ticket(r, a["ticketId"]))
            if req["state"] != "delivery" or t["state"] not in {"pending", "in_progress"} or self.current(r, t)["id"] != a["id"]:
                raise ValueError("Assignment is not the current ready role")
            if any(read(self.store.ticket(r, dep))["state"] != "accepted" for dep in t["blockedBy"]):
                raise ValueError("Ticket prerequisite not accepted")
        if len(self.active()) >= 3:
            raise ValueError("Studio worker capacity exhausted")
        setup = read(self.store.root / "Setup.json")
        if setup.get("status") != "complete":
            raise ValueError("Setup incomplete")
        tier = setup["tiers"][a["tier"]]
        name, eligible = ROLES[a["role"]]
        global_path = STUDIO / "Roles" / (name + ".md")
        if not global_path.is_file():
            raise ValueError("Missing global role document")
        local_path = self.store.root.parent / "LocalRoles" / (name + ".md")
        individual = d.get("individualName") or a["id"]
        a["name"] = name.replace("-", " ") + " " + individual
        a["state"] = "reserved"
        a["setupRevision"] = setup.get("revision")
        a["configuredModel"] = tier["model"]
        a["configuredEffort"] = tier["reasoningEffort"]
        req = read(self.store.request(r))
        parts = [
            "Read and follow your global role: " + str(global_path),
            "Read the local supplement if present: " + str(local_path) if eligible else "This role is global only.",
            "Record paths actually read and report missing required sources or conflicts.",
            "Studio root: " + str(STUDIO),
            "Project root: " + req["projectRoot"],
            "Document root: " + str(self.store.root.parent),
            "Request ID: " + r + "; assignment ID: " + a["id"],
            "Follow the worker steps in " + str(next(iter(sorted((STUDIO / "Workflows").rglob("spawn_sub_agent.md"))))) + "#worker-communication",
        ]
        if a.get("checkpoint"):
            parts.append("Recovery: use the saved checkpoint in your assignment; reconcile unverified operations.")
        self.save(p, a)
        return result(assignmentId=a["id"], name=a["name"], role=a["role"], model=tier["model"],
                      reasoningEffort=tier["reasoningEffort"], freshContext=True, message="\n".join(parts))

    def register_agent(self, d):
        r = d["requestId"]
        p = self.store.find_assignment(r, need(d, "assignmentId"))
        a = read(p)
        worker = need(d, "workerId")
        if a["state"] not in {"reserved", "working", "waiting", "completed", "blocked"}:
            raise ValueError("No dispatch reservation")
        if a.get("workerId") not in (None, worker):
            raise ValueError("Different worker already registered")
        # A fast child may submit before registration; do not resurrect it.
        a.update(state="working" if a["state"] == "reserved" else a["state"], workerId=worker, sessionId=d.get("sessionId"), observedSettings=d.get("observedSettings"))
        self.save(p, a)
        if a["ticketId"]:
            tp = self.store.ticket(r, a["ticketId"])
            t = read(tp)
            if t["state"] == "pending":
                t["state"] = "in_progress"
                self.save(tp, t)
        return result(assignmentId=a["id"], workerId=worker)

    def get_assignment(self, d):
        r = d["requestId"]
        p = self.store.find_assignment(r, need(d, "assignmentId"))
        a = read(p)
        ticket = read(self.store.ticket(r, a["ticketId"])) if a["ticketId"] else None
        assignment = {"id": a["id"], "task": a["task"]}
        for key in ("ticketId", "inputs", "expectedOutput", "purpose", "checkpoint"):
            if a.get(key):
                assignment[key] = a[key]
        if ticket is not None:
            assignment["review"] = a["review"]
        if a.get("attempts"):
            last = a["attempts"][-1]
            assignment["recovery"] = {key: last[key] for key in ("state", "reason")
                                      if last.get(key) is not None and last[key] != ""}
        req = read(self.store.request(r))
        output = result(assignment=assignment, recordPath=str(p))
        guide = assignment_guide(a)
        if guide is not None:
            output["guidePath"] = guide
        if req.get("specPath"):
            output["specPath"] = req["specPath"]
        if ticket is None:
            output["request"] = req["request"]
            if req.get("references"):
                output["references"] = req["references"]
            return output

        output["ticket"] = {key: ticket[key] for key in ("title", "criteria", "documentPath")}
        for key in ("blockedBy", "integrationOwner"):
            if ticket.get(key):
                output["ticket"][key] = ticket[key]
        preceding = []
        for aid in ticket["assignmentOrder"]:
            if aid == a["id"]:
                break
            previous_path = self.store.assignment(r, ticket["id"], aid)
            preceding.append((read(previous_path), previous_path))
        # A correction follows its rejected reviewer; re-review follows the correction.
        relevant_rejection = None
        if preceding:
            previous, _ = preceding[-1]
            if previous.get("result", {}).get("verdict") == "REJECT":
                relevant_rejection = previous["id"]
            elif a["review"]:
                for previous, _ in reversed(preceding):
                    verdict = previous.get("result", {}).get("verdict")
                    if verdict in {"PASS", "REJECT"}:
                        if verdict == "REJECT":
                            relevant_rejection = previous["id"]
                        break
        prior = []
        for previous, previous_path in preceding:
            if not previous.get("result"):
                continue
            saved = previous["result"]
            item = {"id": previous["id"], "role": previous["role"], "recordPath": str(previous_path)}
            for key in ("summary", "verdict"):
                if saved.get(key) is not None and saved[key] != "":
                    item[key] = saved[key]
            if previous["id"] == relevant_rejection:
                for key in ("findings", "evidence", "candidateRevision"):
                    if saved.get(key):
                        item[key] = saved[key]
            elif a["review"] and saved.get("candidateRevision"):
                item["candidateRevision"] = saved["candidateRevision"]
            prior.append(item)
        if prior:
            output["priorResults"] = prior
        return output

    def get_assignment_recovery(self, d):
        p = self.store.find_assignment(d["requestId"], need(d, "assignmentId"))
        a = read(p)
        output = result(assignmentId=a["id"], state=a["state"], workerId=a.get("workerId"))
        # A replacement can retain the old sessionId until registration.
        if a.get("workerId") and a.get("sessionId"):
            output["sessionId"] = a["sessionId"]
        if a.get("checkpoint"):
            output["checkpoint"] = a["checkpoint"]
        if a.get("attempts"):
            output["attempts"] = [
                {key: attempt[key] for key in ("workerId", "state", "reason", "at")
                 if key in attempt and attempt[key] is not None}
                for attempt in a["attempts"]
            ]
        return output

    def submit_result(self, d):
        r = d["requestId"]
        p = self.store.find_assignment(r, need(d, "assignmentId"))
        a = read(p)
        if a.get("review"):
            raise ValueError("Review assignments use SubmitReview")
        if a["state"] == "completed" and a.get("result") == d.get("result"):
            return result(message=notification("ASSIGNMENT_COMPLETED", a["id"]), recordPath=str(p))
        if a["state"] not in ACTIVE:
            raise ValueError("Assignment is not active")
        a["result"] = need(d, "result")
        if not isinstance(a["result"], dict):
            raise ValueError("Result must be an object")
        a["state"] = "completed"
        self.save(p, a)
        return result(message=notification("ASSIGNMENT_COMPLETED", a["id"]), recordPath=str(p))

    def submit_review(self, d):
        r = d["requestId"]
        p = self.store.find_assignment(r, need(d, "assignmentId"))
        a = read(p)
        if not a.get("review") or not a["ticketId"]:
            raise ValueError("Expected ticket reviewer")
        if a["state"] not in ACTIVE:
            if a.get("result", {}).get("verdict") == d.get("verdict") and a.get("result", {}).get("candidateRevision") == d.get("candidateRevision"):
                return result(message=notification("REVIEW_" + d["verdict"], a["id"]), recordPath=str(p))
            raise ValueError("Expected active ticket reviewer")
        verdict = need(d, "verdict")
        if verdict not in ("PASS", "REJECT", "UNVERIFIED"):
            raise ValueError("Invalid verdict")
        findings = need(d, "findings")
        a["result"] = {"verdict": verdict, "findings": findings, "evidence": d.get("evidence", []),
                       "candidateRevision": need(d, "candidateRevision")}
        a["state"] = "completed" if verdict != "UNVERIFIED" else "blocked"
        self.save(p, a)
        if verdict == "UNVERIFIED":
            self.review_notification(r, a["id"], "REVIEW_UNVERIFIED", findings)
        if verdict == "REJECT":
            tp = self.store.ticket(r, a["ticketId"])
            t = read(tp)
            # Idempotent count from recorded independent rejections, not host failures.
            count = sum(1 for aid in t["assignmentOrder"]
                        if read(self.store.assignment(r, t["id"], aid)).get("result", {}).get("verdict") == "REJECT")
            t["reviewFailureCount"] = count
            t["state"] = "paused" if count >= 3 else "revision_required"
            self.save(tp, t)
            if count >= 3:
                self.review_notification(r, a["id"], "OWNER_REVIEW_DECISION", findings)
        return result(message=notification("REVIEW_" + verdict, a["id"]), recordPath=str(p))

    def insert_assignment(self, d):
        r = d["requestId"]
        tp = self.store.ticket(r, need(d, "ticketId"))
        t = read(tp)
        a = self.assignment_record(d.get("assignmentId") or new_id("ASSIGN"), need(d, "role"),
                                   need(d, "task"), t["id"], d)
        if any(p.stem == a["id"] for p in self.store.assignments(r)):
            raise ValueError("Duplicate assignment")
        order = t["assignmentOrder"]
        position = order.index(d["before"]) if d.get("before") else order.index(d["after"]) + 1 if d.get("after") else len(order)
        self.save(self.store.assignment(r, t["id"], a["id"]), a)
        order.insert(position, a["id"])
        self.save(tp, t)
        return result(assignmentId=a["id"])

    def update_assignment(self, d):
        p = self.store.find_assignment(d["requestId"], need(d, "assignmentId"))
        a = read(p)
        if a["state"] not in {"pending", "blocked"}:
            raise ValueError("Only pending/blocked assignments can be edited")
        for key in ("task", "tier", "tierReason", "inputs", "expectedOutput", "review"):
            if key in d:
                a[key] = d[key]
        if "role" in d:
            a["role"] = role_id(d["role"])
        if a["tier"] not in TIERS:
            raise ValueError("Invalid tier")
        self.save(p, a)
        return result(assignmentId=a["id"])

    def remove_assignment(self, d):
        p = self.store.find_assignment(d["requestId"], need(d, "assignmentId"))
        a = read(p)
        if a["state"] != "pending":
            raise ValueError("Only pending assignments can be removed")
        a["state"] = "superseded"
        self.save(p, a)
        return result(assignmentId=a["id"])

    def update_ticket_dependencies(self, d):
        r = d["requestId"]
        tickets = self.ticket_rows(r)
        tid = need(d, "ticketId")
        t = next(t for t in tickets if t["id"] == tid)
        t["blockedBy"] = need(d, "blockedBy")
        self.validate_graph(tickets)
        self.save(self.store.ticket(r, tid), t)
        return result(ticketId=tid)

    def schedule_revision(self, d):
        r = d["requestId"]
        tp = self.store.ticket(r, need(d, "ticketId"))
        t = read(tp)
        if t["state"] not in {"revision_required", "paused"}:
            raise ValueError("No rejected review requiring correction")
        if t["reviewFailureCount"] >= 3 and not d.get("ownerAuthorization"):
            raise ValueError("Owner authorization required after third rejection")
        failed = [read(self.store.assignment(r, t["id"], aid)) for aid in t["assignmentOrder"]]
        reviewer = next(a for a in reversed(failed) if a.get("result", {}).get("verdict") == "REJECT")
        insert_at = t["assignmentOrder"].index(reviewer["id"]) + 1
        correction = self.assignment_record(new_id("ASSIGN"), need(d, "responsibleRole"),
                                            need(d, "task"), t["id"], d)
        review = self.assignment_record(new_id("ASSIGN"), reviewer["role"], reviewer["task"], t["id"],
                                        {**reviewer, "review": True})
        review["inputs"] = reviewer["inputs"] + [correction["id"]]
        for a in (correction, review):
            self.save(self.store.assignment(r, t["id"], a["id"]), a)
        t["assignmentOrder"][insert_at:insert_at] = [correction["id"], review["id"]]
        t["state"] = "in_progress"
        t["revisionAuthorization"] = d.get("ownerAuthorization")
        self.save(tp, t)
        return result(assignmentIds=[correction["id"], review["id"]])

    def accept_ticket(self, d):
        r = d["requestId"]
        p = self.store.ticket(r, need(d, "ticketId"))
        t = read(p)
        if t["state"] not in {"pending", "in_progress"} or self.current(r, t) is not None:
            raise ValueError("Ticket not ready for acceptance")
        assignments = [read(self.store.assignment(r, t["id"], aid)) for aid in t["assignmentOrder"]]
        reviews = [a for a in assignments if a["review"] and a["state"] != "superseded"]
        if not reviews or reviews[-1].get("result", {}).get("verdict") != "PASS":
            raise ValueError("Independent PASS required")
        t["state"] = "accepted"
        t["acceptanceEvidence"] = need(d, "evidence")
        self.save(p, t)
        return result(ticketId=t["id"])

    def review_notification(self, request, assignment, kind, findings):
        data = {"requestId": request, "assignmentId": assignment, "messageType": kind,
                "content": findings, "blocking": True}
        output = self.create_message(data)
        self.history.record("create_message", data, output=output)
        return output

    def create_message(self, d):
        r = d["requestId"]
        mid = new_id("MSG")
        target = role_id(d.get("targetRole", "studio.orchestrator"))
        msg = {"id": mid, "senderAssignmentId": d.get("assignmentId"), "targetRole": target,
               "type": need(d, "messageType"), "content": need(d, "content"),
               "recommendation": d.get("recommendation"), "blocking": bool(d.get("blocking")),
               "replyTo": d.get("replyTo"), "state": "pending"}
        self.save(self.store.message(r, mid), msg)
        if msg["blocking"] and msg["senderAssignmentId"]:
            p = self.store.find_assignment(r, msg["senderAssignmentId"])
            a = read(p)
            if a["state"] == "working":
                a["state"] = "waiting"
                self.save(p, a)
        return result(messageId=mid, message=notification(msg["type"], mid), recordPath=str(self.store.message(r, mid)))

    def get_message(self, d):
        p = self.store.message(d["requestId"], need(d, "messageId"))
        m = read(p)
        delivered = d.get("deliveredReplyId")
        if delivered:
            if not d.get("handled"):
                raise ValueError("deliveredReplyId requires handled=true after verified native delivery")
            reply = read(self.store.message(d["requestId"], delivered))
            if reply.get("type") != "REPLY" or reply.get("replyTo") != m["id"]:
                raise ValueError("Delivered reply does not match the original message")
        if d.get("handled"):
            m["state"] = "handled"
            self.save(p, m)
            if m.get("replyTo") and m["type"] == "REPLY":
                original = read(self.store.message(d["requestId"], m["replyTo"]))
                if original.get("senderAssignmentId"):
                    ap = self.store.find_assignment(d["requestId"], original["senderAssignmentId"])
                    a = read(ap)
                    if a["state"] == "waiting":
                        a["state"] = "working"
                        self.save(ap, a)
            if delivered:
                # A confirmed reply completes the original message and its
                # matching intake decision. Never clear another owner's question.
                ip = self.store.intake(d["requestId"])
                intake = read(ip)
                question = intake.get("outstandingQuestion")
                answer = intake.get("answerAwaitingDelivery")
                question_id = question.get("messageId") if isinstance(question, dict) else None
                answer_id = answer.get("messageId") if isinstance(answer, dict) else None
                if question_id == m["id"]:
                    intake["outstandingQuestion"] = None
                    if answer_id in (None, m["id"]):
                        intake["answerAwaitingDelivery"] = None
                    self.save(ip, intake)
                elif answer_id == m["id"]:
                    intake["answerAwaitingDelivery"] = None
                    self.save(ip, intake)
        return result(message=m, recordPath=str(p))

    def get_reply_message(self, d):
        r = d["requestId"]
        original = read(self.store.message(r, need(d, "messageId")))
        a = read(self.store.find_assignment(r, original["senderAssignmentId"])) if original.get("senderAssignmentId") else None
        answer = self.create_message({**d, "replyTo": original["id"], "messageType": "REPLY",
                                      "targetRole": d.get("targetRole") or (a["role"] if a else "studio.orchestrator")})
        if a:
            answer["recipient"] = a.get("workerId")
        return answer

    def report_blocker(self, d):
        return self.create_message({**d, "messageType": "BLOCKER", "blocking": True})

    def request_assignment_change(self, d):
        return self.create_message({**d, "messageType": "REQUEST_ASSIGNMENT_CHANGE", "blocking": True,
                                    "targetRole": "studio.orchestrator"})

    def save_checkpoint(self, d):
        p = self.store.find_assignment(d["requestId"], need(d, "assignmentId"))
        a = read(p)
        a["checkpoint"] = need(d, "checkpoint")
        self.save(p, a)
        return result(recordPath=str(p))

    def recover_assignment(self, d):
        p = self.store.find_assignment(d["requestId"], need(d, "assignmentId"))
        a = read(p)
        if a["state"] in DONE:
            raise ValueError("Completed assignment cannot be recovered")
        mode = need(d, "mode")
        if mode == "reuse":
            if not a.get("workerId"):
                raise ValueError("No registered worker to reuse; reconcile actual identity")
            a["state"] = "working"
        elif mode == "replace":
            if not d.get("verifiedStopped"):
                raise ValueError("Verify previous worker stopped or unavailable")
            a["attempts"].append({"workerId": a["workerId"], "state": a["state"], "checkpoint": a.get("checkpoint"),
                                  "reason": d.get("reason"), "at": now()})
            a["workerId"] = None
            a["state"] = "pending"
        elif mode == "stop":
            if not d.get("verifiedStopped"):
                raise ValueError("Verify previous worker stopped")
            a["attempts"].append({"workerId": a["workerId"], "state": a["state"], "checkpoint": a.get("checkpoint"), "reason": d.get("reason"), "at": now()})
            a["workerId"] = None
            a["state"] = "blocked"
        else:
            raise ValueError("Unknown recovery mode")
        self.save(p, a)
        return result(assignmentId=a["id"], state=a["state"])

    def create_helper_assignment(self, d):
        r = d["requestId"]
        a = self.assignment_record(d.get("assignmentId") or new_id("HELPER"), need(d, "role"), need(d, "task"), None, d)
        if any(p.stem == a["id"] for p in self.store.assignments(r)):
            raise ValueError("Duplicate assignment")
        a["purpose"] = need(d, "purpose")
        self.save(self.store.assignment(r, None, a["id"]), a)
        return result(assignmentId=a["id"])

    def update_ticket(self, d):
        r = d["requestId"]
        p = self.store.ticket(r, need(d, "ticketId"))
        t = read(p)
        for key in ("title", "criteria", "documentPath", "integrationOwner", "accountableRole"):
            if key in d:
                t[key] = role_id(d[key]) if key == "accountableRole" else d[key]
        if "assignmentOrder" in d:
            order = d["assignmentOrder"]
            if set(order) != set(t["assignmentOrder"]) or len(order) != len(t["assignmentOrder"]):
                raise ValueError("Reordering must preserve assignment IDs")
            completed = [aid for aid in t["assignmentOrder"] if read(self.store.assignment(r, t["id"], aid))["state"] in DONE]
            if [aid for aid in order if aid in completed] != completed:
                raise ValueError("Preserve historical handoff order")
            t["assignmentOrder"] = order
        self.save(p, t)
        return result(ticketId=t["id"])

    def set_workflow_state(self, d):
        r = d["requestId"]
        p = self.store.ticket(r, d["ticketId"]) if d.get("ticketId") else self.store.request(r)
        v = read(p)
        state = need(d, "state")
        if state not in ({"paused", "cancelled", "pending", "in_progress"} if d.get("ticketId") else {"paused", "cancelled", "delivery", "intake"}):
            raise ValueError("Invalid pause/resume state")
        if v["state"] in {"accepted", "done", "cancelled"} and state not in {"paused", "cancelled"} and not d.get("explicitReopen"):
            raise ValueError("Explicit reopening required")
        if d.get("ticketId") and v.get("reviewFailureCount", 0) >= 3 and state in {"pending", "in_progress"}:
            raise ValueError("Use ScheduleRevision with owner authorization")
        v["state"] = state
        v["stateReason"] = need(d, "reason")
        self.save(p, v)
        return result(state=state)

    def record_merge(self, d):
        r = d["requestId"]
        p = self.store.request(r)
        req = read(p)
        tickets = self.ticket_rows(r)
        if not tickets or any(t["state"] != "accepted" for t in tickets):
            raise ValueError("All tickets must be accepted")
        if any(a["state"] in ACTIVE for a in self.local_assignments(r)):
            raise ValueError("Active workers remain")
        req["merge"] = need(d, "evidence")
        req["state"] = "done"
        self.save(p, req)
        return result(action="COMPLETE")

    def get_status(self, d):
        rows = []
        paths = [self.store.request(d["requestId"])] if d.get("requestId") else sorted(self.store.requests.glob("*/Request.json"))
        for path in paths:
            req = read(path)
            r = req["id"]
            rows.append({"requestId": r, "state": req["state"], "recordPath": str(path),
                         "tickets": [{"id": t["id"], "state": t["state"], "blockedBy": t["blockedBy"],
                                      "reviewFailureCount": t["reviewFailureCount"]} for t in self.ticket_rows(r)],
                         "active": [{"id": a["id"], "state": a["state"], "workerId": a["workerId"]}
                                    for a in self.local_assignments(r) if a["state"] in ACTIVE]})
        return result(requests=rows)

    def list_locks(self, d):
        locks = []
        for p in sorted(self.store.locks.glob("*.json")):
            try:
                locks.append(read(p))
            except (OSError, ValueError):
                locks.append({"path": str(p), "state": "changing or unreadable"})
        return result(locks=locks)

    def build_final_report(self, d):
        r = d["requestId"]
        req = read(self.store.request(r))
        return result(request=req, recordPath=str(self.store.request(r)), tickets=self.ticket_rows(r), results=[
            {"id": a["id"], "role": a["role"], "task": a["task"], "ticketId": a["ticketId"],
             "state": a["state"], "review": a["review"], "inputs": a.get("inputs", []),
             "result": a.get("result"),
             "recordPath": str(self.store.assignment(r, a["ticketId"], a["id"]))}
            for a in self.local_assignments(r)])
