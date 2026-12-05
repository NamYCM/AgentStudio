# ACCEPT_PLAN

- Step 1: Validate the submitted plan according to [AcceptWorkPlan](../../Orchestrator/AcceptWorkPlan.md), including ticket links, ordered roles, accountable owners and blockers.
- Step 2: Act on validation.

  **If:** Gaps remain
  - Step 1: Set planReady false with [RecordIntake](../../Orchestrator/RecordIntake.md).
  - Step 2: Return corrections to the same PM (recover it if unavailable).
  - Step 3: Return to [Next Action](../../../Roles/Orchestrator.md#6-next-action).

  **Else:**
  - Step 1: Run AcceptWorkPlan.
  - Step 2: Return to [Next Action](../../../Roles/Orchestrator.md#6-next-action).
