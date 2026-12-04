# AcceptWorkPlan

Publish the reviewed PM handoff for delivery.

```powershell
python -B "<studio-root>/Tools/Orchestrator/accept_work_plan.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId. Before calling, validate scope, spec, tickets, criteria, role coverage, owner confirmation, testing seams and independent reviews; return gaps to PM.

**Result:** Returns GET_NEXT_ACTION.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile request, intake and PM state before retrying.
