# InsertAssignment

Insert a role into a ticket's ordered handoffs.

```powershell
python -B "<studio-root>/Tools/Project-Manager/insert_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--ticket-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; ticketId; role; task; optional assignmentId, before or after (existing assignment ID, omit to append), review, tier, tierReason, inputs, expectedOutput.

**Result:** Returns assignmentId. Reconcile affected scope, criteria and reviews before telling controller to resume.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile the ticket order and assignment record before retrying; avoid duplicate inserts.
