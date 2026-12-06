# GetAssignmentRecovery

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_assignment_recovery.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId.

Missing identity or silence does not prove the worker stopped.

**If:** Nonzero exit
- Correct IDs or reconcile missing records; do not infer worker liveness from missing data.
