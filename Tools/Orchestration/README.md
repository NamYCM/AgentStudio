# Dispatch planner

For production, follow [GetNextAction](../Orchestrator/GetNextAction.md). For standalone diagnostics, use [Invoke-Plan](Invoke-Plan.md).

## Test

- Step 1: Run from the Studio root:

  ```powershell
  python -m unittest discover -s Tools/Orchestration -p test_dispatch_plan.py
  python -B Tools/Orchestration/plan.py Tools/Orchestration/example.json
  ```

- Step 2: Verify the example selects ENGINE-A and ENGINE-B, defer INTEGRATE, and return WAIT as afterBatch.
