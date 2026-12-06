# Orchestrator dispatch

Do not open delegated role documents.

- Step 1: Dispatch the returned assignments in order.

  **For each:** Assignment ID
  - Run [GetSpawnSubAgentMessage](../../Orchestrator/GetSpawnSubAgentMessage.md), including its [RegisterAgent](../../Orchestrator/RegisterAgent.md) continuation.

  **If:** Spawn or registration fails or cannot be verified
  - Stop the batch. Follow [Recovery](Reconcile.md); stop if unresolved.

- Step 2: Run [GetNextAction](../../Orchestrator/GetNextAction.md) with current host observations and received message IDs.
