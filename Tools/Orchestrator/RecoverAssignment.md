# RecoverAssignment

Restore or release an interrupted assignment without losing history.

## Execute

1. Use Python 3.10+ and the resolved absolute Studio and document roots. Do not read Python source.
2. Supply the parameters below as UTF-8 JSON through stdin or a JSON input file under the authorized document root. The flags `--request-id`, `--ticket-id`, `--assignment-id`, `--message-id` may supply matching scalar IDs instead. Use actual values; no placeholder IDs in production.

**Parameters:** requestId; assignmentId; mode (reuse, replace, or stop after confirmed cancellation/interruption); verifiedStopped (true only after verifying old worker stopped/unavailable, required for replace or stop); reason (actual evidence).

```powershell
python -B "<studio-root>/Tools/Orchestrator/recover_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

For stdin omit `--input` and pipe one JSON object (UTF-8; in Windows PowerShell 5.1 set the native pipeline encoding). For an ID-only call in an interactive terminal, use the scalar flags without JSON.

3. Parse one JSON object on stdout. Exit 0 and `status: ok` means success; nonzero / `status: error` means stop and correct or reconcile the reported problem. Do not assume a failed multi-record operation did not write any records.

**Result:** Returns state; reuse existing worker or dispatch replacement after reconciliation. Never release an uncertain reservation blindly.
