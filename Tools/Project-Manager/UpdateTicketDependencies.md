# UpdateTicketDependencies

```powershell
python -B "<studio-root>/Tools/Project-Manager/update_ticket_dependencies.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--ticket-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; ticketId; blockedBy (array; empty allowed).

Pause affected work until reconciliation is complete.

**If:** Nonzero exit or status is not `ok`
- Correct invalid dependencies or reconcile the ticket state before retrying.
