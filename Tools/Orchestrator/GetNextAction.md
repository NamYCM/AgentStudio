# GetNextAction

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_next_action.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; hostFreeSlots (observed additional slots, integer including 0); hostActiveWorkerIds (optional actual active IDs including nested workers); eventMessageIds (optional IDs from actual native notifications); hostFailure (boolean); ownerQuestionPending (boolean); deferredOwnerMessageIds (optional actual IDs of pending owner questions deferred because an already-presented question is outstanding).

**If:** Exit 0 and status is `ok`
- Follow the returned `guidePath` (relative to Studio root) using the same result.

**Else:**
- Correct observed inputs or reconcile recorded state before replanning.

Never infer host capacity from silence.
