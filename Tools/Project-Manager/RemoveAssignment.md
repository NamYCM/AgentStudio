# RemoveAssignment

Remove only unstarted assignments.

```powershell
python -B "<studio-root>/Tools/Project-Manager/remove_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId.

Preserve required independent review.

**If:** Nonzero exit or status is not `ok`
- Reconcile assignment state before retrying; preserve historical records.
