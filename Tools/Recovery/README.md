# Legacy checkpoint utility

**If:** Recorded workflow assignment
- Use [SaveCheckpoint](../AllWorker/SaveCheckpoint.md) and [GetAssignmentRecovery](../Orchestrator/GetAssignmentRecovery.md). Do not maintain a second checkpoint registry or run the legacy utility during production.

**Else:**
- Preserve historical records; use `checkpoint.mjs --help` for standalone use.
