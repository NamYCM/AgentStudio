# RegisterAgent

Call after successful native spawn.

```powershell
python -B "<studio-root>/Tools/Orchestrator/register_agent.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; workerId (actual host ID); sessionId (optional observed); observedSettings (optional model/effort evidence).

Do not invent settings.

**If:** Event arrives before registration
- Reconcile actual worker state.

**If:** Nonzero exit or status is not `ok`
- Reconcile the reservation and actual worker identity before retrying.
