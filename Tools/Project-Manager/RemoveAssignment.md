# RemoveAssignment

Supersede an unstarted assignment without deleting its history.

```powershell
python -B "<studio-root>/Tools/Project-Manager/remove_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId.

**Result:** Returns status only. Preserve required independent review.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile assignment state before retrying; preserve historical records.
