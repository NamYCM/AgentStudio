# AcceptTicket

Record controller acceptance of a completed independently reviewed ticket.

```powershell
python -B "<studio-root>/Tools/Orchestrator/accept_ticket.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--ticket-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; ticketId; evidence (review reference or structured evidence).

**Result:** Returns status only. Only after required independent PASS and all assigned handoffs.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile ticket state and review evidence before retrying.
