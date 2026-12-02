# Dispatch planner

`dispatch_plan.py` is the deterministic planner used by the Python workflow engine. Recorded production uses [GetNextAction](../Orchestrator/GetNextAction.md). The legacy [CLI](Invoke-Plan.md) remains available only for standalone diagnostics.

## Test

From the Studio root:

```powershell
python -m unittest discover -s Tools/Orchestration -p test_dispatch_plan.py
python -B Tools/Orchestration/plan.py Tools/Orchestration/example.json
```

The example must select ENGINE-A and ENGINE-B, defer INTEGRATE, and return YIELD as afterBatch.
