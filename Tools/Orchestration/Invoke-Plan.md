# Invoke the dispatch planner

For the root Orchestrator in verified Codex event-driven mode: run `plan.py` before the first PM dispatch, each delivery/review batch, and rescheduling when an event or recovery requires a scheduling decision. Handle [replies to existing workers](../../Workflows/Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/Replies-to-Existing-Workers.md) directly. One invocation per scheduling boundary; reuse its result until facts change.

## 1. Build the snapshot

Use the current PM/ticket records, resource ownership and received host events. If you need a JSON example, consult [example.json](example.json). Supply observed facts for every field.

| Field | Source and meaning |
| --- | --- |
| `hostFreeSlots` | Additional dispatch capacity of the actual host, not its total limit. |
| `activeWorkers` | All running/in-flight workers (including PM, nested research and reviewers): actual `id`, `ticketId`, exclusive `resources`. |
| `acceptedTickets` | Ticket IDs accepted by Orchestrator; an implementation handoff alone is not acceptance. |
| `candidates` | One current role per unfinished ticket, in dispatch priority order: assignment `id`, `ticketId`, `blockedBy` prerequisite IDs, exclusive `resources`, `authorized` and `inputsReady` booleans. Include the fresh PM as a synthetic intake ticket before production tickets exist. |
| `pendingEvents` | IDs of received actionable events awaiting handling. |
| `controllerActionPending` | Required controller decision, acceptance or merge not yet handled. |
| `ownerQuestionPending` | Actual unresolved owner question. |
| `ownershipUncertain` | Explicit unresolved ownership, operation or host failure. |

Use canonical resource keys for overlapping files/subsystems, Editor and Git leases under [Ownership and Editor](../../Workflows/Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/Ownership-and-Editor.md); equality of keys is the planner's conflict test. Account for an idle PM awaiting an owner decision as a reservation. Keep replies out of the candidate list. Later roles become candidates only after their prerequisite handoffs are verified.

**Complete when:** every actual worker/reservation and current assignment is accounted for, all required fields have grounded values, and unknown ownership is marked for reconciliation. Resolve missing capacity facts before planning; never infer free slots from silence.

## 2. Execute the tool

Use the verified Python interpreter (3.10+) and the absolute Studio root resolved by the entry command. Supply the snapshot as UTF-8 JSON on stdin or through a file under the authorized document root. Prefer stdin for a transient snapshot; reuse the existing record if a file is needed, rather than keeping a second task registry.

File input, from any working directory:

```powershell
python -B "<studio-root>/Tools/Orchestration/plan.py" "<snapshot-path>"
```

For stdin, omit the snapshot-path argument and pipe the actual JSON into the same command. In Windows PowerShell 5.1, set the native pipeline encoding in a child scope. Here `$snapshotJson` holds the JSON string and `$plannerPath` holds the absolute path to plan.py.

```powershell
& {
    $OutputEncoding = [System.Text.UTF8Encoding]::new($false)
    $snapshotJson | python -B $plannerPath
}
```

On POSIX, use a quoted UTF-8 heredoc. Substitute actual paths and the verified interpreter before execution. Use `example.json` only for a smoke test, never for a production decision.

**Complete when:** the process exits 0 and stdout parses as one JSON object with a recognized `action`. On nonzero exit or invalid output, use stderr to correct the actual input or invocation error. If the tool remains unavailable, follow [Missing capabilities](../../Workflows/Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/Missing-Capabilities.md); do not invent a successful plan.

## 3. Apply the result

| `action` | Required action |
| --- | --- |
| `RECONCILE` | Resolve the reported ownership/host uncertainty using [Recovery](../../Workflows/Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/Recovery-and-Handoffs.md), then replan. |
| `HANDLE_EVENT` | Process the actual pending events/controller work, then replan. |
| `DISPATCH` | Execute the entire ordered `dispatch` batch with native dispatch tools and the [assignment and naming instructions](../../Workflows/Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/spawn_sub_agent.md#spawn-a-sub-agent). Record real worker IDs and retain `deferred` reasons in existing records when required. Once every selected dispatch succeeds and no relevant state changes, apply `afterBatch` directly. Reuse this plan for the whole batch. On a failed dispatch or changed event/capacity/resource state, reconcile and replan. |
| `YIELD` | Immediately apply [post-dispatch waiting](../../Workflows/Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/After-Orchestrator-Dispatch.md), including when no new worker was spawned. |
| `ASK_OWNER` | Relay the outstanding question and end the turn; preserve the pending decision and resume the same worker when answered. |
| `STOP` | No eligible dispatch and no active worker. Report an actual blocker or finish only after required acceptance/merge criteria pass. |

**Complete when:** all selected dispatches are accounted for and the returned next action is applied. `YIELD` ends the current turn; it is not workflow completion. The planner remains dormant until a real scheduling event. It computes from the supplied snapshot; native Codex tools perform dispatch and wake.
