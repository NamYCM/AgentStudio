# SubmitResult

Record a non-review worker's completed handoff.

```powershell
python -B "<studio-root>/Tools/AllWorker/submit_result.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; result (object: summary, outputs, evidence, limitations, changedFiles and role-specific information).

**Result:** Returns message and recordPath.

- Step 1: Return message via native final response. Independent reviews use Submit Review.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile assignment state and result before retrying.
