# Resume a studio task

- Step 1: Use [Get Status](../../Tools/GetStatus.md) to identify the request by ID or unambiguous request.

  **If:** Ambiguous request
  - Step 1: Ask for clarification.

  Preserve latest authority. Explicit scoped resume lifts a pause only for the authorized scope via [Set Workflow State](../../Tools/Orchestrator/SetWorkflowState.md); accepted/cancelled work requires explicit reopening or new scope. Resume extends no review budget.
- Step 2: Follow [Recovery](../../Tools/ActionGuide/Orchestrator/Reconcile.md).

  **If:** Interrupted intake
  - Step 1: Inspect saved Intake.json decisions and outstanding question/answer; use the recovery tool for PM worker state.

    **If:** Same PM is available
    - Step 1: Reuse it.

    **Else:**
    - Step 1: Replace using the verified recovery tool with saved request, decisions and outstanding question/answer.

  Reconcile uncertain answer delivery before replay. Do not restart confirmed intake.
- Step 3: Reuse approved scope and accepted evidence; reverify changed/uncertain work. Report recovered task, remaining work, verification and blockers. Return to the caller's next step. Resume is on demand, not background restart.
