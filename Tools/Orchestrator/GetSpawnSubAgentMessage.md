# GetSpawnSubAgentMessage

Do not open delegated role documents.

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_spawn_sub_agent_message.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; individualName (optional).

**If:** Exit 0 and status is `ok`
- Use the returned name, model, reasoningEffort, freshContext and message for native dispatch. Follow the invoking dispatch procedure.

**Else:**
- Reconcile the reservation and actual native spawn state before retrying.
