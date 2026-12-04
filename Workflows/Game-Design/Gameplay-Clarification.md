# Gameplay clarification

- Step 1: Any worker sends Orchestrator the case, unclear rule, source links and dependent work.
- Step 2: Orchestrator routes the case to the assigned GD.

  **If:** Ticket needs a new role
  - Step 1: PM updates it before dispatch.

  Unrelated ready work continues.

- Step 3: GD's answer cites authoritative rules and states expected case behavior, rationale, affected dependencies/criteria and documentation updated or pending.
- Step 4: Orchestrator routes out-of-authority changes and human decisions to their owners.

  **If:** Spec/tickets change
  - Step 1: Obtain PM reconciliation.

- Step 5: Orchestrator returns the resolved sources/criteria to consumers before resuming affected work.
- Step 6: Engineering and QA use that canonical answer without inventing behavior or retrofitting acceptance criteria to the submission; QA remains independent.
