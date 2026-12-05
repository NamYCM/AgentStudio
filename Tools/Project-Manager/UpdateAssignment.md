# UpdateAssignment

Change only pending or blocked assignments after reconciliation.

```powershell
python -B "<studio-root>/Tools/Project-Manager/update_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; any changed role, task, tier, tierReason, inputs, expectedOutput, review.

Do not alter completed history.

**If:** Nonzero exit or status is not `ok`
- Correct the fields or reconcile assignment state before retrying.
