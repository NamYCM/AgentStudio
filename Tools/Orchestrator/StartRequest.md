# StartRequest

Call only for a new authorized Implement request. Resume existing IDs explicitly.

```powershell
python -B "<studio-root>/Tools/Orchestrator/start_request.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; request (owner's current text); projectRoot (absolute path); references (optional array of authorized references).

**If:** Exit 0 and status is `ok`
- Continue with Get Next Action using the returned requestId.

**Else:**
- Reconcile existing request and intake records before retrying; resume an existing request explicitly.
