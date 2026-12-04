# Recovery and handoffs

- Step 1: Use [Get Status](../../GetStatus.md) and the relevant [Get Assignment Recovery](../../Orchestrator/GetAssignmentRecovery.md) worker identity/state/checkpoint. Verify old worker/process liveness and pending operations before replay or replacement.
- Step 2: Preserve approved sources, authored artifacts, accountable owner, review failures and pending decisions. Reconstruct missing handoffs from actual evidence; label unknowns.
- Step 3: Reconcile the worker.

  **If:** Worker is available
  - Step 1: Reuse it.

  **Else:**
  - Step 1: Run [Recover Assignment](../../Orchestrator/RecoverAssignment.md) with verified stopped/unavailable evidence and dispatch the same assignment.

  Do not infer stopped from silence. Host failures are interruptions, not product review failures.

  **If:** Controls remain unavailable
  - Step 1: Record blocker and stop retries; never claim success without evidence.

  **If:** Controls are unavailable
  - Step 1: Follow [Missing capabilities](../../../Workflows/Orchestrator/Missing-Capabilities.md).

- Step 4: Select the continuation.

  **If:** Returned RECONCILE action
  - Step 1: After successful reconciliation, return to [Next Action](../../../Roles/Orchestrator.md#6-next-action); otherwise report the blocker.

  **Else if:** Called by another procedure
  - Step 1: Return to that caller.
