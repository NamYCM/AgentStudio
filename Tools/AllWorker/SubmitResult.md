# SubmitResult

For non-review handoffs only; independent reviewers use Submit Review.

```powershell
python -B "<studio-root>/Tools/AllWorker/submit_result.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; result (object: summary, outputs, evidence, limitations, changedFiles and role-specific information).

**If:** Exit 0 and status is `ok`
- Return the generated `message` via native final response.

**Else:**
- Reconcile assignment state and result before retrying.
