# CreateHelperAssignment

Create a request-level PM reconciliation, Game Design clarification or merge-conflict helper. Supply requestId, role, task, purpose, optional tier, inputs, expectedOutput. Returns assignmentId. Dispatch through Get Next Action; preserve existing owner/PM authority and affected pauses.

1. Supply the described parameters as UTF-8 JSON on stdin or in an input file. Use resolved absolute roots and actual IDs.
2. Execute without reading source:

```powershell
python -B "<studio-root>/Tools/Orchestrator/create_helper_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

3. Parse stdout as JSON. Exit 0/status ok succeeds; otherwise reconcile the error before retrying.
