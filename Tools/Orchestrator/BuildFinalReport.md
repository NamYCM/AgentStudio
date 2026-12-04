# BuildFinalReport

Retrieve recorded outcome and evidence for final reporting.

```powershell
python -B "<studio-root>/Tools/Orchestrator/build_final_report.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId.

**Result:** Returns requestId, state, recordPath and available spec/merge/state reason. Tickets contain identity, title, state, document/evidence links, authored deliverables, review verdicts and unresolved assignments; nonaccepted tickets may include blockers and review count. Request-level helper outcomes are separate. Each result has a record path for role-specific details. Resolved rejected reviews and superseded assignments are omitted from the summary but preserved in records. Do not equate authored deliverables with acceptance; identify limitations and blockers.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Correct the request ID or reconcile missing records; report unavailable evidence.
