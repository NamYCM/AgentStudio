# Legacy dispatch planner

Use only for standalone diagnostics. For production, follow [GetNextAction](../Orchestrator/GetNextAction.md). Do not reconstruct dispatch snapshots.

- To exercise the legacy CLI independently, pass a snapshot matching [example.json](example.json) as a positional JSON file path or pipe UTF-8 JSON on stdin:

  ```powershell
  python -B "<studio-root>/Tools/Orchestration/plan.py" "<snapshot-path>"
  ```

Use a compatible Python interpreter; no AgentStudio Setup is required.

**If:** Exit 0
- Use the returned diagnostic plan.

**Else:**
- Inspect the error and correct the snapshot.

