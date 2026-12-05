# GetAssignment

```powershell
python -B "<studio-root>/Tools/AllWorker/get_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId.

**If:** Nonzero exit or status is not `ok`
- Correct IDs or reconcile missing records; do not proceed without assignment context.

**Else:**
- Use the returned assignment and applicable request/ticket context. Read only relevant linked records/documents.

  **If:** Interrupted work with saved checkpoint
  - Use the checkpoint to reconcile interrupted work.

  **If:** guidePath returned
  - Follow it relative to Studio root.

  **Else:**
  - Follow the assigned role workflow; use assignment.review to distinguish independent review from delivery.
