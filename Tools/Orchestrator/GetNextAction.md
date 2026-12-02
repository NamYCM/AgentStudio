# GetNextAction

Compute the next controller action from stored state and observed host facts.

## Execute

1. Use Python 3.10+ and the resolved absolute Studio and document roots. Do not read Python source.
2. Supply the parameters below as UTF-8 JSON through stdin or a JSON input file under the authorized document root. The flags `--request-id`, `--ticket-id`, `--assignment-id`, `--message-id` may supply matching scalar IDs instead. Use actual values; no placeholder IDs in production.

**Parameters:** requestId; hostFreeSlots (observed additional slots, integer including 0); hostActiveWorkerIds (optional actual active IDs including nested workers); eventMessageIds (optional IDs from actual native notifications); hostFailure (boolean); ownerQuestionPending (boolean).

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_next_action.py" --document-root "<document-root>" --input "<input-json-path>"
```

For stdin omit `--input` and pipe one JSON object (UTF-8; in Windows PowerShell 5.1 set the native pipeline encoding). For an ID-only call in an interactive terminal, use the scalar flags without JSON.

3. Parse one JSON object on stdout. Exit 0 and `status: ok` means success; nonzero / `status: error` means stop and correct or reconcile the reported problem. Do not assume a failed multi-record operation did not write any records.

**Result:** DISPATCH: ordered dispatch assignment IDs, afterBatch; HANDLE_EVENT: messageIds; ACCEPT_TICKET and SCHEDULE_REVISION: ticketId; STOP: reason and deferred candidates when available; RECONCILE: reason when available; ACCEPT_PLAN, MERGE, ASK_OWNER, YIELD, COMPLETE: action only. Never infer host capacity from silence. Apply the controller steps.
