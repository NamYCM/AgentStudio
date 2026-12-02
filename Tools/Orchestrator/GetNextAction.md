# GetNextAction

Compute the next controller action from stored state and observed host facts.

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_next_action.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; hostFreeSlots (observed additional slots, integer including 0); hostActiveWorkerIds (optional actual active IDs including nested workers); eventMessageIds (optional IDs from actual native notifications); hostFailure (boolean); ownerQuestionPending (boolean).

**Result:** DISPATCH: ordered dispatch assignment IDs, afterBatch; HANDLE_EVENT: messageIds; ACCEPT_TICKET and SCHEDULE_REVISION: ticketId; STOP: reason and deferred candidates when available; RECONCILE: reason when available; ACCEPT_PLAN, MERGE, ASK_OWNER, YIELD, COMPLETE: action only. Never infer host capacity from silence. Apply the controller steps.

**Error:** Exit 0 / `status: ok` succeeds; otherwise correct observed inputs or reconcile recorded state before replanning.
