# BuildFinalReport

Retrieve recorded outcome and evidence for final reporting.

## Execute

1. Use Python 3.10+ and the resolved absolute Studio and document roots. Do not read Python source.
2. Supply the parameters below as UTF-8 JSON through stdin or a JSON input file under the authorized document root. The flags `--request-id`, `--ticket-id`, `--assignment-id`, `--message-id` may supply matching scalar IDs instead. Use actual values; no placeholder IDs in production.

**Parameters:** requestId.

```powershell
python -B "<studio-root>/Tools/Orchestrator/build_final_report.py" --document-root "<document-root>" --input "<input-json-path>"
```

For stdin omit `--input` and pipe one JSON object (UTF-8; in Windows PowerShell 5.1 set the native pipeline encoding). For an ID-only call in an interactive terminal, use the scalar flags without JSON.

3. Parse one JSON object on stdout. Exit 0 and `status: ok` means success; nonzero / `status: error` means stop and correct or reconcile the reported problem. Do not assume a failed multi-record operation did not write any records.

**Result:** Returns requestId, state, recordPath and available spec/merge/state reason. Tickets contain identity, title, state, document/evidence links, authored deliverables, review verdicts and unresolved assignments; nonaccepted tickets may include blockers and review count. Request-level helper outcomes are separate. Each result has a record path for role-specific details. Resolved rejected reviews and superseded assignments are omitted from the summary but preserved in records. Do not equate authored deliverables with acceptance; identify limitations and blockers.
