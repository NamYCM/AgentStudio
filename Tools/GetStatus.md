# GetStatus

Return compact recorded status without starting production.

```powershell
python -B "<studio-root>/Tools/get_status.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId (optional; omit for all).

**Result:** Returns requests with ticket/dependency/worker summaries and record paths. Distinguish recorded from observed host status.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Correct the scope or reconcile unavailable records; report gaps without resuming work.
