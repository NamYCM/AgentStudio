# UpdateTicket

Update only reconciled tickets.

```powershell
python -B "<studio-root>/Tools/Project-Manager/update_ticket.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path or pipe one UTF-8 JSON object on stdin; use actual values. Do not read Python source.

**Parameters:** requestId; ticketId; only changed title, criteria, documentPath, integrationOwner, accountableRole or assignmentOrder (all existing IDs; preserve completed order).

**If:** Exit 0 and status is `ok`
- Update canonical documents and notify controller.

**Else:**
- Correct fields or reconcile the ticket before retrying.
