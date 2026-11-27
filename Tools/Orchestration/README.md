# Dispatch planner

Python 3.10+, standard library only. `plan.py` computes a dispatch batch and next controller action from a JSON snapshot.

For verified Codex root dispatch or rescheduling, follow [Invoke the dispatch planner](Invoke-Plan.md). The guide owns the snapshot, invocation and result contract.

## Test

From the Studio root:

```powershell
python -m unittest discover -s Tools/Orchestration -p test_dispatch_plan.py
python -B Tools/Orchestration/plan.py Tools/Orchestration/example.json
```

The example must select ENGINE-A and ENGINE-B, defer INTEGRATE, and return YIELD as afterBatch.
