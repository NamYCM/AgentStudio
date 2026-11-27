# Production delivery

## Dispatch authority

Record the worker’s file or subsystem scope, acceptance check and shared-resource order on the ticket. Dispatch authorizes reproduction, edits, verification, repairs and commits within that scope. The scheduled successor takes the Editor or Git index after checking the previous owner’s recorded release. Workers report delivery, a blocker, an ownership conflict or a decision beyond their authority. Orchestrator retains dispatch and acceptance.

## Ticket dispatch

1. At PM handoff or resume, read each ticket’s `Blocked by` issue IDs and ordered role handoffs. Return missing assignments, unresolved blocker references or dependency cycles to PM for correction.
2. Select unfinished, authorized tickets with no active worker. A ticket is ready when the Orchestrator has accepted every issue in `Blocked by` (or the list is empty) and the next role has its inputs and resources. For eligible tickets, [dispatch the ready batch](../Roles/Orchestrator.md#orchestrator-dispatch).
3. On each ticket, dispatch only the current role. At handoff the worker records its output or blocker, releases its resources and ends the assignment. The Orchestrator assigns the next role listed on the ticket. For reviewer handoffs, act on the [reported verdict](Independent-Review.md#review-verdict). On rejection, follow [review failures and escalation](Independent-Review.md#review-failures-and-escalation).
4. Recheck the tickets after each handoff, acceptance or change in blockers, resources or capacity. Start newly eligible work as soon as a slot is available, even while other tickets are running. Record the dependency, conflicting resource or capacity limit for work that must wait.

Agree needed event/data interfaces and asset parameters before dependent integration. Name the integration owner and coordinate shared files/editor leases. Art/UX owns visual judgment even when Engineering writes procedural effects. Audio joins when sound feedback is in scope. GD owns gameplay above PM and may update spec gameplay. Pause affected work until PM reconciles tickets/assignments and Orchestrator resumes it.

## Delivery and acceptance

Workers implement their deliverable, perform appropriate checks, and submit artifacts with evidence. Cross-discipline outputs must integrate into a playable result; passing individual checks alone does not establish integration. Independent QA checks functional outcomes, and the assigned peers check discipline quality. The final required PASS is sufficient for the Orchestrator to record ticket acceptance. Skip controller-side evidence review and repeat testing. Acceptance clears this ticket from its dependents’ outstanding blockers.

Ask the owner for major creative/scope decisions, external spending, destructive actions, public release and reserved milestones. Routine assignment, implementation choices and acceptance remain delegated. Stop only affected branches when a dependency is blocked. Preserve checkpoints and report next action/owner.
