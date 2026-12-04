# Orchestrator dispatch

Execute the returned DISPATCH batch; do not open delegated role documents.

- Step 1: Process the ordered batch while facts remain unchanged.

  **For each:** Selected assignment ID
  - Step 1: Run [Get Spawn Sub Agent Message](../../Orchestrator/GetSpawnSubAgentMessage.md). This reserves a slot and builds role paths, model/effort and exact message without reading role rules.
  - Step 2: Invoke the native isolated spawn with the returned parameters.

    **If:** Failure or uncertainty
    - Step 1: Follow [Recovery](Reconcile.md); do not repeat an uncertain spawn.
  - Step 3: Run [Register Agent](../../Orchestrator/RegisterAgent.md) with the real worker ID and observed settings.

- Step 2: Select the continuation.

  **If:** Facts changed
  - Step 1: Return to [Next Action](../../../Roles/Orchestrator.md#6-next-action).

  **Else:**
  - Step 1: Follow the returned afterBatchGuidePath using the same tool result.
