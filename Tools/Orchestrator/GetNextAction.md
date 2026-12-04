# GetNextAction

Compute the next controller action from stored state and observed host facts.

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_next_action.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; hostFreeSlots (observed additional slots, integer including 0); hostActiveWorkerIds (optional actual active IDs including nested workers); eventMessageIds (optional IDs from actual native notifications); hostFailure (boolean); ownerQuestionPending (boolean).

**Result:** action and guidePath (relative to Studio root). DISPATCH also returns ordered dispatch assignment IDs, afterBatch and afterBatchGuidePath. HANDLE_EVENT returns messageIds; ACCEPT_TICKET and SCHEDULE_REVISION return ticketId; STOP and RECONCILE include reason/deferred candidates when available.

- Step 1: Follow the returned guidePath with this result.

  **If:** Dispatch completed and facts remain unchanged
  - Step 1: Follow afterBatchGuidePath.

Never infer host capacity from silence.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Correct observed inputs or reconcile recorded state before replanning.
