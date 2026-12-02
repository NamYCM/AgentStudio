# GetSpawnSubAgentMessage

Reserve one selected assignment and construct its exact native spawn payload; do not open role documents.

## Execute

1. Use Python 3.10+ and the resolved absolute Studio and document roots. Do not read Python source.
2. Supply the parameters below as UTF-8 JSON through stdin or a JSON input file under the authorized document root. The flags `--request-id`, `--ticket-id`, `--assignment-id`, `--message-id` may supply matching scalar IDs instead. Use actual values; no placeholder IDs in production.

**Parameters:** requestId; assignmentId; individualName (optional).

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_spawn_sub_agent_message.py" --document-root "<document-root>" --input "<input-json-path>"
```

For stdin omit `--input` and pipe one JSON object (UTF-8; in Windows PowerShell 5.1 set the native pipeline encoding). For an ID-only call in an interactive terminal, use the scalar flags without JSON.

3. Parse one JSON object on stdout. Exit 0 and `status: ok` means success; nonzero / `status: error` means stop and correct or reconcile the reported problem. Do not assume a failed multi-record operation did not write any records.

**Result:** Returns name, model, reasoningEffort, freshContext and message. The message supplies role paths, roots, IDs and worker guide, not task/request/reference content. Invoke native isolated spawn once using those values; then Register Agent with the selected assignment ID and actual worker ID. If dispatch fails, reconcile before releasing the reservation.
