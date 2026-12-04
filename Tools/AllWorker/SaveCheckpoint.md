# SaveCheckpoint

Save a meaningful progress/recovery snapshot in the assignment record.

```powershell
python -B "<studio-root>/Tools/AllWorker/save_checkpoint.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; checkpoint (object containing actual verified/saved work, remaining work, pending operations, evidence and next safe action).

**Result:** Returns recordPath. Unknown operations remain unknown until inspected.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile the saved checkpoint before retrying; do not assume progress was persisted.
