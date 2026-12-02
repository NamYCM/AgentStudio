# GetAssignmentRecovery

Read only the operational context needed to reconcile an interrupted worker.

## Execute

1. Use Python 3.10+ and the resolved absolute Studio and document roots. Do not read Python source.
2. Supply the parameters below as UTF-8 JSON through stdin or a JSON input file under the authorized document root. The flags `--request-id`, `--ticket-id`, `--assignment-id`, `--message-id` may supply matching scalar IDs instead. Use actual values; no placeholder IDs in production.

**Parameters:** requestId; assignmentId.

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_assignment_recovery.py" --document-root "<document-root>" --input "<input-json-path>"
```

For stdin omit `--input` and pipe one JSON object (UTF-8; in Windows PowerShell 5.1 set the native pipeline encoding). For an ID-only call in an interactive terminal, use the scalar flags without JSON.

3. Parse one JSON object on stdout. Exit 0 and `status: ok` means success; nonzero / `status: error` means stop and correct or reconcile the reported problem.

**Result:** Returns assignmentId, state, current workerId (null if unregistered), sessionId when a current registered worker has one, checkpoint when saved, and previous attempts (worker identity, state, reason, timestamp when present; no repeated checkpoint snapshots). No task, ticket criteria, spec or prior deliverables are returned. Verify actual worker/process liveness and pending operations before using Recover Assignment; missing identity or silence does not prove the worker stopped.
