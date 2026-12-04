# Dispatch planner

`dispatch_plan.py` is the deterministic planner used by the Python workflow engine. Recorded production uses [GetNextAction](../Orchestrator/GetNextAction.md). The legacy [CLI](Invoke-Plan.md) remains available only for standalone diagnostics.

## Test

- Step 1: Run from the Studio root:

  ```powershell
  python -m unittest discover -s Tools/Orchestration -p test_dispatch_plan.py
  python -B Tools/Orchestration/plan.py Tools/Orchestration/example.json
  ```

- Step 2: Verify the example selects ENGINE-A and ENGINE-B, defer INTEGRATE, and return YIELD as afterBatch.
