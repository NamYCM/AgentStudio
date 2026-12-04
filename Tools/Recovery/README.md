# Legacy checkpoint utility

`checkpoint.mjs` is retained for compatibility with existing standalone data and historical checkpoints. 

**If:** Recorded workflow assignment
- Step 1: Use [SaveCheckpoint](../AllWorker/SaveCheckpoint.md) and [GetAssignmentRecovery](../Orchestrator/GetAssignmentRecovery.md). Do not maintain a second checkpoint registry or run the legacy utility during production.

 Preserve old records as historical evidence. The standalone script's `--help` describes its original interface.
