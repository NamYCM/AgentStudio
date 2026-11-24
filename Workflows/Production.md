# Production delivery

1. Every Implement request completes [fresh PM intake](Request-to-Feature.md). PM assesses disciplines through [Role assignment](Role-Assignment.md) and produces linked spec/tickets with accountable/contributing roles, dependencies and reviews.
2. Orchestrator checks the [PM handoff](../Templates/PM-Handoff.md), returns incomplete assignments to PM and alone [dispatches/schedules delivery and review workers](spawn_sub_agent.md). PM may spawn research workers during intake; PM does not dispatch delivery.

## Deliverable breakdown

Break initiatives into playable milestones and assessable outputs. Each output links its spec/ticket and has an accountable discipline owner, contributing roles, consumer contract, files/assets, dependencies, integration owner and independent review. Keep future work coarse; detail only what is ready to assign. If an unresolved decision prevents delivery, isolate it as a bounded investigation with a concrete answer/output, not a compulsory preliminary stage for every task.

## Dispatch authority

Record the workerâ€™s file or subsystem scope, acceptance check and shared-resource order on the ticket. Dispatch authorizes reproduction, edits, verification, repairs and commits within that scope. The scheduled successor takes the Editor or Git index after checking the previous ownerâ€™s recorded release. Workers report delivery, a blocker, an ownership conflict or a decision beyond their authority. Orchestrator retains dispatch and acceptance.

## Parallel execution

Run ready independent deliverables concurrently, up to three active workers including PM, research workers and reviewers. Art/UX direction and Engineering timing investigation can proceed together against provisional shared intent. QA can prepare scenarios early. Record the specific dependency, resource conflict or capacity reason when independent streams run sequentially. Review waits for the artifact it assesses.

Agree needed event/data interfaces and asset parameters before dependent integration. Name the integration owner and coordinate shared files/editor leases. Art/UX owns visual judgment even when Engineering writes procedural effects. Audio joins when sound feedback is in scope. GD owns gameplay above PM and may update spec gameplay. Pause affected work until PM reconciles tickets/assignments and Orchestrator resumes it.

## Delivery and acceptance

Workers implement their deliverable, perform appropriate checks, and submit artifacts with evidence. Cross-discipline outputs must integrate into a playable result; passing individual checks alone does not establish integration. Independent QA checks functional outcomes, and the peers selected under [Role assignment](Role-Assignment.md) check discipline quality. Correct failed criteria and retest affected behavior. Orchestrator records acceptance after all required evidence passes.

Ask the owner for major creative/scope decisions, external spending, destructive actions, public release and reserved milestones. Routine assignment, implementation choices and acceptance remain delegated. Stop only affected branches when a dependency is blocked. Preserve checkpoints and report next action/owner.

Immediately before marking the accepted task Done, the Orchestrator follows the [merge guide](merge-guide.md).
