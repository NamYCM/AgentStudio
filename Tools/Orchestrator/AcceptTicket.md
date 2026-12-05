# AcceptTicket

Call only after required independent PASS and all assigned handoffs.

```powershell
python -B "<studio-root>/Tools/Orchestrator/accept_ticket.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--ticket-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; ticketId; evidence (review reference or structured evidence).

**If:** Nonzero exit or status is not `ok`
- Reconcile ticket state and review evidence before retrying.
