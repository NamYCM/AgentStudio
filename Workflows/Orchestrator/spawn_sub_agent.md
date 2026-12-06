# Spawn a sub-agent

**If:** Recorded workflow assignment
- Use [Orchestrator dispatch](../../Tools/ActionGuide/Orchestrator/Dispatch.md).

**Else if:** Setup/bootstrap, standalone maintenance or nested helper without a recorded workflow assignment
- Use the standalone instructions below.

## Standalone helpers



- Step 1: Select the configured Medium model and reasoning effort unless an explicit owner instruction or applicable role rule selects another tier. For a worker-reported exception, reconcile the assignment against its cited condition. Record the exception and purpose. Validate the mapping and actual host controls. If unavailable, obtain a supported configuration or substitute decision under [Missing capabilities](Missing-Capabilities.md).
- Step 2: Use available host capacity up to three active workers across the Studio. Count PM, researchers and reviewers. Record the task, role, agent/session, deliverable, accountable task owner, dependencies, acceptance criteria, reviewer, setup revision and configured model, effort and tier. Record observed settings or their unavailability.
- Step 3: Send the inputs for this assignment:

  **If:** Fresh PM intake
  - Use no-history dispatch. Supply only the current request, required instructions, roots/configuration and relevant source references. If isolation is unavailable, block affected intake.

  **Else if:** New delivery or review
  - Use fresh context. Pass the ticket, roots, candidate or prerequisite handoff, relevant sources and assignment-specific changes.

  **Else if:** Recovery replacement
  - Pass the saved assignment and reconciled state.
- Step 4: Pass the [Standalone worker communication](../AllWorker/Standalone-Worker-Communication.md) path to the helper. Nested parents use bounded native waits for their children. A standalone helper’s parent owns the result, maintains independence and routes reserved decisions to the owner. On interrupted work follow [Recovery](../../Tools/ActionGuide/Orchestrator/Reconcile.md).
