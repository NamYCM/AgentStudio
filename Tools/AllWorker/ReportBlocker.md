# ReportBlocker

```powershell
python -B "<studio-root>/Tools/AllWorker/report_blocker.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; content (what is blocked, source/evidence and decision/action needed); recommendation (optional); targetRole (default Orchestrator).

**If:** Nonzero exit
- Reconcile whether the blocker was recorded before retrying.
