# GetSpawnSubAgentMessage

Reserve one selected assignment and construct its exact native spawn payload; do not open role documents.

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_spawn_sub_agent_message.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; individualName (optional).

**Result:** Returns name, model, reasoningEffort, freshContext and message. The message supplies role paths, roots, IDs and worker guide, not task/request/reference content. Invoke native isolated spawn once using those values; then Register Agent with the selected assignment ID and actual worker ID. If dispatch fails, reconcile before releasing the reservation.

**Error:** Exit 0 / `status: ok` succeeds; otherwise reconcile the reservation and actual native spawn state before retrying.
