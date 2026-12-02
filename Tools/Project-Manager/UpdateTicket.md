# UpdateTicket

Update a reconciled ticket. Supply requestId, ticketId and only changed title, criteria, documentPath, integrationOwner, accountableRole or assignmentOrder (all existing IDs, preserve completed order). Returns status only. Update canonical documents and notify controller.

1. Supply the described parameters as UTF-8 JSON on stdin or in an input file. Use resolved absolute roots and actual IDs.
2. Execute without reading source:

```powershell
python -B "<studio-root>/Tools/Project-Manager/update_ticket.py" --document-root "<document-root>" --input "<input-json-path>"
```

3. Parse stdout as JSON. Exit 0/status ok succeeds; otherwise reconcile the error before retrying.
