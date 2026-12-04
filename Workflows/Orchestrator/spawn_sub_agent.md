# Spawn a sub-agent

**If:** Recorded workflow assignment
- Step 1: Use [Orchestrator dispatch](../../Tools/ActionGuide/Orchestrator/Dispatch.md).

**Else if:** Setup/bootstrap, standalone maintenance or nested helper without a recorded workflow assignment
- Step 1: Use the standalone instructions below.

## Standalone helpers



- Step 1: Select the configured Medium model and reasoning effort unless an explicit owner instruction or applicable role rule selects another tier. For a worker-reported exception, reconcile the assignment against its cited condition. Record the exception and purpose. Validate the mapping and actual host controls. If unavailable, obtain a supported configuration or substitute decision under [Missing capabilities](Missing-Capabilities.md).
- Step 2: Use available host capacity up to three active workers across the Studio. Count PM, researchers and reviewers. Record the task, role, agent/session, deliverable, accountable task owner, dependencies, acceptance criteria, reviewer, setup revision and configured model, effort and tier. Record observed settings or their unavailability.
- Step 3: Send the inputs for this assignment:

  **If:** Fresh PM intake
  - Step 1: Use no-history dispatch. Supply only the current request, required instructions, roots/configuration and relevant source references. If isolation is unavailable, block affected intake.

  **Else if:** New delivery or review
  - Step 1: Use fresh context. Pass the ticket, roots, candidate or prerequisite handoff, relevant sources and assignment-specific changes.

  **Else if:** Recovery replacement
  - Step 1: Pass the saved assignment and reconciled state.
- Step 4: Pass a pointer to **Standalone worker communication** in this document. Nested parents use bounded native waits for their children. A standalone helper’s parent owns the result, maintains independence and routes reserved decisions to the owner. On interrupted work follow [Recovery](../../Tools/ActionGuide/Orchestrator/Reconcile.md).

## Worker communication

Every recorded worker receives this section in its generated spawn message; these instructions apply regardless of discipline. Do not duplicate the entry point in individual role rules.

- Step 1: Run [Get Assignment](../../Tools/AllWorker/GetAssignment.md) before performing role work to obtain the task and applicable request or ticket inputs. Read only applicable sources. Record paths actually read in the checkpoint or result. Missing or conflicting required rules block affected work.
- Step 2: Perform the assignment.

  **If:** Get Assignment returns guidePath
  - Step 1: Follow that guide relative to the Studio root.

  **Else:**
  - Step 1: Perform the assigned role workflow.

  At meaningful saved boundaries run [Save Checkpoint](../../Tools/AllWorker/SaveCheckpoint.md); do not spend separate turns on routine progress.
- Step 3: Handle interruptions when applicable.

  **If:** A blocker/decision forces a pause
  - Step 1: Run [Report Blocker](../../Tools/AllWorker/ReportBlocker.md) or [Create Message](../../Tools/AllWorker/CreateMessage.md) with meaningful content and evidence.

    **If:** Role change
    - Step 1: Use [Request Assignment Change](../../Tools/AllWorker/RequestAssignmentChange.md).
  - Step 2: Send the returned notification to the parent using native messaging. Pause only dependent work.
  - Step 3: When a reply arrives run [Get Message](../../Tools/AllRole/GetMessage.md), apply the answer and mark handled.
- Step 4: On completion, submit only if needed.

  **If:** The selected procedure already submitted the result or plan
  - Step 1: Do not submit it again.

  **Else if:** Retrieved assignment has review: true
  - Step 1: Run [Submit Review](../../Tools/AllWorker/SubmitReview.md).

  **Else:**
  - Step 1: Run [Submit Result](../../Tools/AllWorker/SubmitResult.md).

  Return the generated notification as the native final response. Do not reproduce detailed records in chat.

## Standalone worker communication

- Step 1: Work silently and record progress in the authorized ticket or evidence.

  **If:** Blocker or decision forces a pause
  - Step 1: Send an interim message.

- Step 2: Return one final response with result and evidence link.

Nested parents use bounded native waits and own their results; preserve independence and route reserved decisions to the owner.
