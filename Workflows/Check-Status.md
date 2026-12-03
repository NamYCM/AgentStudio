# Check studio status

## Assemble an evidenced snapshot

1. Run [Get Status](../Tools/GetStatus.md) for the selected scope; use returned JSON record paths and current Status/Handoff references. Fetch linked brief, assignment, checkpoint, work-log and evidence sections only for missing, stale, contradictory or requested facts. Follow recorded paths rather than assuming a task layout.
2. Include checkpoint revision/freshness and unresolved interruption reasons when relevant. Inspect host execution status for recorded agents without starting/resuming production; [dispatch only bounded report preparation/review](Orchestrator/spawn_sub_agent.md#standalone-helpers) authorized by this request. Checkpoints and terminal events do not establish acceptance.
3. Follow [status reporting](Orchestrator/Status-Board-Reporting.md). Account for every in-scope task, including review/pending states. Separate recorded lifecycle from observed execution; completed means accepted. Derive next work from dependencies/readiness and report evidence gaps or contradictions without changing states.

## Run checkpoint

Save progress at meaningful boundaries. On interruption, unreliable context or a change in task assignment, follow [Recovery](../Tools/ActionGuide/Orchestrator/Reconcile.md).

## Present and save

Render the board in chat and save a timestamped Markdown snapshot under the resolved document root's existing reports location, or `Reports/` if none exists. Link snapshot and source records; add a dependency diagram only if it clarifies next tasks.
