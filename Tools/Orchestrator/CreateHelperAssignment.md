# CreateHelperAssignment

For PM reconciliation, Game Design clarification or merge-conflict helpers, preserve owner/PM authority and affected pauses.

```powershell
python -B "<studio-root>/Tools/Orchestrator/create_helper_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path or pipe one UTF-8 JSON object on stdin; use actual values. Do not read Python source.

**Parameters:** requestId; role; task; purpose; optional tier, inputs, expectedOutput.

**If:** Exit 0 and status is `ok`
- Dispatch the returned assignmentId through Get Next Action.

**Else:**
- Reconcile helper records before retrying; do not create duplicate helpers.
