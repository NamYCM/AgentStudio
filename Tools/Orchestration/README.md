# Dispatch planner

Deterministic Python 3.10+ (standard library only), no dependencies, API calls, background process or model inference. Computes a batch and next action from current controller facts. It does not spawn agents or end a model turn itself.

From the Studio root:

    python -m unittest discover -s Tools/Orchestration -p test_dispatch_plan.py
    python Tools/Orchestration/plan.py Tools/Orchestration/example.json

Use the same verified Python executable as the other Studio Python tools (replace `python` with `python3` or the actual executable if necessary). Pass a UTF-8 JSON snapshot on stdin (PowerShell: pipe a JSON here-string; POSIX: a quoted heredoc), or use an authorized runtime snapshot path. Derive inputs from existing ticket/PM/ownership records and latest host events. Do not create a second registry or poll during idle time.

## Snapshot

- hostFreeSlots: additional capacity of the actual host, not its total limit. Derive from verified controls and known live workers; do not assume unknown slots.
- activeWorkers: actual running/in-flight workers, including PM, research and reviewers, with unique id, ticketId and resources (exclusive canonical resource keys). Include nested workers reported by PM. Unknown ownership sets ownershipUncertain. An idle PM awaiting an answer remains reserved; for a follow-up to that same PM, reconcile its reservation into a single candidate and actual host capacity without counting it twice.
- acceptedTickets: IDs accepted by the Orchestrator, not merely implemented.
- candidates: current role/assignment only, one per ticket, in priority order. Fields: id, ticketId, blockedBy (prerequisite ticket IDs), resources, authorized, inputsReady. Use synthetic IDs for PM intake/follow-ups before tickets exist. Normalize equivalent/overlapping file, Editor and Git leases to the same key; the helper compares exact strings. Include later roles only after the preceding handoff is verified.
- pendingEvents: IDs of received, unhandled actionable events.
- controllerActionPending: required controller work from an actual event (e.g. acceptance/merge), not speculative preparation.
- ownerQuestionPending: actual outstanding owner question to relay.
- ownershipUncertain: explicit unresolved ownership, operation or host failure.

## Decision

- HANDLE_EVENT / RECONCILE: handle the actual event/uncertainty only, then recompute.
- DISPATCH: prepare selected assignments, spawn each selected ID, record returned worker IDs. If all succeed and no relevant event or resource/capacity change arrived, use afterBatch directly. If something changes or fails, handle it and recompute before yielding.
- YIELD: active work exists but no eligible action. Apply host wait/yield contract. Never rerun planner while idle.
- ASK_OWNER: relay actual question and end turn; independent ready work already dispatched. Keep question pending until answered.
- STOP: no eligible dispatch and no active worker. NOT proof of completion. Accept/merge/report if criteria satisfied; otherwise report actual blocker.

The Studio cap of three and one active worker per ticket are enforced within the supplied snapshot. Correct host facts, ticket readiness and canonical resource keys remain the controller's responsibility.
