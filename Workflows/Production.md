# Production delivery

1. Every Implement request completes [fresh PM intake](Request-to-Feature.md). PM assesses disciplines through [Role assignment](Role-Assignment.md) and produces linked spec/tickets with accountable/contributing roles, dependencies and reviews.
2. Orchestrator checks the [PM handoff](../Templates/PM-Handoff.md), returns incomplete assignments to PM and alone [dispatches/schedules delivery and review workers](spawn_sub_agent.md). PM may spawn research workers during intake; PM does not dispatch delivery.

## Deliverable breakdown

Break initiatives into playable milestones and assessable outputs. Each output links its spec/ticket and has an accountable discipline owner, contributing roles, consumer contract, files/assets, dependencies, integration owner and independent review. Keep future work coarse; detail only what is ready to assign. If an unresolved decision prevents delivery, isolate it as a bounded investigation with a concrete answer/output, not a compulsory preliminary stage for every task.

## Dispatch authority

Record the workerâ€™s file or subsystem scope, acceptance check and shared-resource order on the ticket. Dispatch authorizes reproduction, edits, verification, repairs and commits within that scope. The scheduled successor takes the Editor or Git index after checking the previous ownerâ€™s recorded release. Workers report delivery, a blocker, an ownership conflict or a decision beyond their authority. Orchestrator retains dispatch and acceptance.

## Ticket dispatch

1. At PM handoff or resume, read each ticket’s `Blocked by` issue IDs and ordered role handoffs. Return missing assignments, unresolved blocker references or dependency cycles to PM for correction.
2. Select unfinished, authorized tickets with no active worker. A ticket is ready when the Orchestrator has accepted every issue in `Blocked by` (or the list is empty) and the next role has its inputs and resources. In verified Codex event-driven mode, **before dispatching any ready ticket**, follow [Invoke the dispatch planner](../Tools/Orchestration/Invoke-Plan.md) for the complete batch and next action. In other modes, dispatch one worker per ready ticket until host capacity or the Studio limit of three active workers is reached. PM, research workers and reviewers count toward that limit. Two ready tickets may each need an Engineer.
3. On each ticket, dispatch only the current role. At handoff the worker records its output or blocker, releases its resources and ends the assignment. The Orchestrator assigns the next role listed on the ticket. For reviewer handoffs, act on the [reported verdict](Independent-Review.md#review-verdict). On rejection, follow [review failures and escalation](Independent-Review.md#review-failures-and-escalation).
4. Recheck the tickets after each handoff, acceptance or change in blockers, resources or capacity. Start newly eligible work as soon as a slot is available, even while other tickets are running. Record the dependency, conflicting resource or capacity limit for work that must wait.
See the [worked example](Production-Example.md) for two ready tickets and a dependent third.

Agree needed event/data interfaces and asset parameters before dependent integration. Name the integration owner and coordinate shared files/editor leases. Art/UX owns visual judgment even when Engineering writes procedural effects. Audio joins when sound feedback is in scope. GD owns gameplay above PM and may update spec gameplay. Pause affected work until PM reconciles tickets/assignments and Orchestrator resumes it.

## Delivery and acceptance

Workers implement their deliverable, perform appropriate checks, and submit artifacts with evidence. Cross-discipline outputs must integrate into a playable result; passing individual checks alone does not establish integration. Independent QA checks functional outcomes, and the peers selected under [Role assignment](Role-Assignment.md) check discipline quality. The final required PASS is sufficient for the Orchestrator to record ticket acceptance. Skip controller-side evidence review and repeat testing. When all tickets are accepted, proceed directly to the merge guide and mark Done after integration completes. Acceptance clears this ticket from its dependents’ outstanding blockers.

Ask the owner for major creative/scope decisions, external spending, destructive actions, public release and reserved milestones. Routine assignment, implementation choices and acceptance remain delegated. Stop only affected branches when a dependency is blocked. Preserve checkpoints and report next action/owner.

Immediately before marking the accepted task Done, the Orchestrator follows the [merge guide](merge-guide.md).
