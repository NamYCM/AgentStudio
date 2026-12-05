# BuildFinalReport

```powershell
python -B "<studio-root>/Tools/Orchestrator/build_final_report.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId.

- Use returned results and relevant record paths for reporting. Distinguish authored deliverables from accepted work; identify limitations and blockers.

**If:** Nonzero exit or status is not `ok`
- Correct the request ID or reconcile missing records; report unavailable evidence.
