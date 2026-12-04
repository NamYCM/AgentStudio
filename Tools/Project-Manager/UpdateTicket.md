# UpdateTicket

Update a reconciled ticket. Supply requestId, ticketId and only changed title, criteria, documentPath, integrationOwner, accountableRole or assignmentOrder (all existing IDs, preserve completed order). Returns status only. Update canonical documents and notify controller.

```powershell
python -B "<studio-root>/Tools/Project-Manager/update_ticket.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path or pipe one UTF-8 JSON object on stdin; use actual values. Do not read Python source.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Correct fields or reconcile the ticket before retrying.
