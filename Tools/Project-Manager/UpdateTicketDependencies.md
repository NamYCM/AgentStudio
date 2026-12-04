# UpdateTicketDependencies

Replace one ticket's prerequisite IDs, checking the graph.

```powershell
python -B "<studio-root>/Tools/Project-Manager/update_ticket_dependencies.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--ticket-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; ticketId; blockedBy (array; empty allowed).

**Result:** Returns status only. Pause affected work until reconciliation is complete.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Correct invalid dependencies or reconcile the ticket state before retrying.
