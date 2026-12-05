# ScheduleRevision

```powershell
python -B "<studio-root>/Tools/Orchestrator/schedule_revision.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--ticket-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; ticketId; responsibleRole; task (failed criteria, evidence and correction scope); ownerAuthorization (explicit owner decision required from third rejection onward).

- Keep unaffected tickets running.

**If:** Material assignment/scope change
- PM reconciles the change.

**If:** Nonzero exit or status is not `ok`
- Reconcile the ticket's ordered assignments and review history before retrying; avoid duplicate revisions.
