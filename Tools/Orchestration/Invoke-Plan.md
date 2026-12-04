# Legacy dispatch planner

Retained for standalone diagnostics and existing tests, not for recorded production assignments. Production uses [GetNextAction](../Orchestrator/GetNextAction.md); do not reconstruct dispatch snapshots or run the legacy CLI in the live workflow.

- Step 1: To exercise the legacy CLI independently, pass a snapshot matching [example.json](example.json) as a positional JSON file path or pipe UTF-8 JSON on stdin:

  ```powershell
  python -B "<studio-root>/Tools/Orchestration/plan.py" "<snapshot-path>"
  ```

Use a compatible Python interpreter; no AgentStudio Setup is required.

**If:** Exit 0
- Step 1: Use the returned diagnostic plan.

**Else:**
- Step 1: Inspect the error and correct the snapshot.

This command does not reserve workers or mutate workflow records.
