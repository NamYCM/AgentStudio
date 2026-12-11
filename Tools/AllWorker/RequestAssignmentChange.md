# RequestAssignmentChange

```powershell
python -B "<studio-root>/Tools/AllWorker/request_assignment_change.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; content (needed change and reason); recommendation (proposed role/order).

**If:** Nonzero exit
- Reconcile whether the request was recorded before retrying.
