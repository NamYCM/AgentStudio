# Lightweight checkpoints

Use bundled `checkpoint.mjs` with Node.js; resolve it from this directory and select the authorized document root and existing task directory explicitly. No API calls or external dependencies. Each assignment owns `<task-dir>/Checkpoints/<assignment-id>.json`; the designated worker record writer registers that path in Assignments/Status. A successor owns a new checkpoint and links the old one.

## Write with normal work

Create an initial checkpoint before substantive edits, then update after meaningful saved work, before long operations and at handoff. Batch these writes with ordinary work; no dedicated record-only turn is required.

```powershell
$checkpointTool = (Resolve-Path 'Tools/Recovery/checkpoint.mjs').Path
# $documentRoot and $taskDir are resolved absolute, authorized paths.
@'
{
  "taskId": "TASK-A", "assignmentId": "A-ENGINE-1",
  "role": "engineering", "agentId": "engineer-1", "sessionId": "actual-session-id",
  "revision": 0, "state": "working",
  "references": ["Brief.md v1; scope/budget", "Assignments.md#A-ENGINE-1; ownership, sources, prior failures"],
  "verified": [],
  "savedUnverified": ["engine.js: movement saved; artifact hash in Engine-Report.md; not yet tested"],
  "remaining": ["Run movement checks", "Implement combat", "Submit for independent review"],
  "ownedPaths": ["project/game/engine.js"],
  "pendingOperations": ["Movement tests about to start; outcome unknown"],
  "nextAction": "Inspect test results, then implement combat under Brief v1"
}
'@ | node $checkpointTool write --document-root $documentRoot --task-dir $taskDir --assignment A-ENGINE-1
```

Use actual identities, or explicitly `unavailable` with dispatch references when not exposed; reconcile identity before replacement. `revision` is the expected current revision, initially 0; successful writes increment it and supply UTC `updatedAt` and `schemaVersion`. States: `working`, `submitted`, `interrupted`, `blocked`. All arrays contain short strings; empty arrays are valid. Include actual check results and file/build versions or evidence links. `verified` is not independent acceptance without supporting review. Preserve unknown command outcomes in `pendingOperations` until inspected. Keep secrets/raw transcripts out; checkpoint text is never executed.

```powershell
node $checkpointTool show --document-root $documentRoot --task-dir $taskDir --assignment A-ENGINE-1
```

The helper returns only path/revision/state after writing. It caps a snapshot at 16 KiB, validates fields/identity/revision, confines writes to the document root, rejects symlink/junction traversal below it and uses a per-checkpoint lock. A flushed temporary file is atomically renamed over the snapshot. A crash before rename leaves the previous snapshot authoritative; temporary files are uncommitted evidence. After a crash, inspect worker/process liveness and file revision before removing the exact stale lock. Atomic replacement cannot guarantee durability against every power/hardware failure. It does not validate worker claims or provide a background resume service.
