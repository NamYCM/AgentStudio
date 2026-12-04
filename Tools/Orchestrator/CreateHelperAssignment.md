# CreateHelperAssignment

Create a request-level PM reconciliation, Game Design clarification or merge-conflict helper. Supply requestId, role, task, purpose, optional tier, inputs, expectedOutput. Returns assignmentId. Dispatch through Get Next Action; preserve existing owner/PM authority and affected pauses.

```powershell
python -B "<studio-root>/Tools/Orchestrator/create_helper_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path or pipe one UTF-8 JSON object on stdin; use actual values. Do not read Python source.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile helper records before retrying; do not create duplicate helpers.
