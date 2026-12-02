# RegisterAgent

Record the real native worker identity after successful spawn.

```powershell
python -B "<studio-root>/Tools/Orchestrator/register_agent.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; workerId (actual host ID); sessionId (optional observed); observedSettings (optional model/effort evidence).

**Result:** Returns status only. Do not invent settings. If an event arrives before registration, reconcile actual worker state.

**Error:** Exit 0 / `status: ok` succeeds; otherwise reconcile the reservation and actual worker identity before retrying.
