# SetWorkflowState

Record an explicit scoped owner pause, cancellation or resume.

```powershell
python -B "<studio-root>/Tools/Orchestrator/set_workflow_state.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--ticket-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; optional ticketId; state (paused, cancelled, delivery, intake, in_progress); reason (owner authority and scope).

**Result:** Returns status only.

**If:** Native stop/pause authorized
- Step 1: Apply it separately.

Accepted/cancelled work requires reopening or new scope; preserve review count.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile recorded state and authorized native operations before retrying.
