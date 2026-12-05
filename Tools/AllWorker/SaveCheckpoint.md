# SaveCheckpoint

```powershell
python -B "<studio-root>/Tools/AllWorker/save_checkpoint.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; checkpoint (object containing actual verified/saved work, remaining work, pending operations, evidence and next safe action).

- Inspect unknown operations before reporting their outcome.

**If:** Nonzero exit or status is not `ok`
- Reconcile the saved checkpoint before retrying; do not assume progress was persisted.
