# Spawn a sub-agent

For a recorded workflow assignment, use [Orchestrator dispatch](../../Tools/ActionGuide/Orchestrator/Dispatch.md). For setup/bootstrap, standalone maintenance and nested helpers without a recorded workflow assignment, use the standalone instructions below.

## Standalone helpers



1. Select the configured Medium model and reasoning effort unless an explicit owner instruction or applicable role rule selects another tier. For a worker-reported exception, reconcile the assignment against its cited condition. Record the exception and purpose. Validate the mapping and actual host controls. If unavailable, obtain a supported configuration or substitute decision under [Missing capabilities](Missing-Capabilities.md).
2. Use available host capacity up to three active workers across the Studio. Count PM, researchers and reviewers. Record the task, role, agent/session, deliverable, accountable task owner, dependencies, acceptance criteria, reviewer, setup revision and configured model, effort and tier. Record observed settings or their unavailability.
3. Send the inputs for this assignment:
   - **Fresh PM intake** — Use no-history dispatch. Supply only the current request, required instructions, roots/configuration and relevant source references. If isolation is unavailable, block affected intake.
   - **New delivery or review** — Use fresh context. Pass the ticket, roots, candidate or prerequisite handoff, relevant sources and assignment-specific changes.
   - **Recovery replacement** — Pass the saved assignment and reconciled state.
4. Pass a pointer to **Standalone worker communication** in this document. Nested parents use bounded native waits for their children. A standalone helper’s parent owns the result, maintains independence and routes reserved decisions to the owner. On interrupted work follow [Recovery](../../Tools/ActionGuide/Orchestrator/Reconcile.md).

## Worker communication

Every recorded worker receives this section in its generated spawn message; these instructions apply regardless of discipline. Do not duplicate the entry point in individual role rules.

1. Run [Get Assignment](../../Tools/AllWorker/GetAssignment.md) before performing role work to obtain the task and applicable request or ticket inputs. Read only applicable sources. Record paths actually read in the checkpoint or result. Missing or conflicting required rules block affected work.
2. If Get Assignment returns guidePath, follow that guide relative to the Studio root; otherwise perform the assigned role workflow. At meaningful saved boundaries run [Save Checkpoint](../../Tools/AllWorker/SaveCheckpoint.md); do not spend separate turns on routine progress.
3. If a blocker/decision forces a pause, run [Report Blocker](../../Tools/AllWorker/ReportBlocker.md) or [Create Message](../../Tools/AllWorker/CreateMessage.md) with meaningful content and evidence. For role change use [Request Assignment Change](../../Tools/AllWorker/RequestAssignmentChange.md). Send the returned notification to the parent using native messaging. Pause only dependent work. When a reply arrives run [Get Message](../../Tools/AllRole/GetMessage.md), apply the answer and mark handled.
4. On completion run [Submit Result](../../Tools/AllWorker/SubmitResult.md), or [Submit Review](../../Tools/AllWorker/SubmitReview.md) when the retrieved assignment has review: true. When the selected procedure already submits the result or plan, do not submit it again. Return the generated notification as the native final response. Do not reproduce detailed records in chat.

## Standalone worker communication

Work silently and record progress in the authorized ticket or evidence. Send an interim message only when a blocker or decision forces a pause. Return one final response with result and evidence link. Nested parents use bounded native waits and own their results; preserve independence and route reserved decisions to the owner.
