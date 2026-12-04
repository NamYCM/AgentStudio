# StartRequest

Create a new authorized Implement request and a fresh PM assignment.

```powershell
python -B "<studio-root>/Tools/Orchestrator/start_request.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; request (owner's current text); projectRoot (absolute path); references (optional array of authorized references).

**Result:** Returns requestId and recordPath.

- Step 1: Continue with Get Next Action.

Existing IDs require explicit resume.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile existing request and intake records before retrying; resume an existing request explicitly.
