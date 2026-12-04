# GetAssignmentRecovery

Read only the operational context needed to reconcile an interrupted worker.

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_assignment_recovery.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId.

**Result:** Returns assignmentId, state, current workerId (null if unregistered), sessionId when a current registered worker has one, checkpoint when saved, and previous attempts (worker identity, state, reason, timestamp when present; no repeated checkpoint snapshots). No task, ticket criteria, spec or prior deliverables are returned. Verify actual worker/process liveness and pending operations before using Recover Assignment; missing identity or silence does not prove the worker stopped.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Correct IDs or reconcile missing records; do not infer worker liveness from missing data.
