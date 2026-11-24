# Check studio status

## Assignment and execution

Resolve the studio root as `..` from this file. Read [Studio Workflow](../Workflows/Studio-Workflow.md), apply its [Setup gate](../Workflows/Studio-Workflow.md#setup-gate), and use [Role assignment](../Workflows/Role-Assignment.md). Follow their controller authority, tier, ownership, independent-review and recovery rules within this command's scope. Fresh PM intake applies only when entered through [Implement](studio-implement-task.md). User instructions take precedence.

## Assemble an evidenced snapshot

1. Start with the selected scope's task index and current Status/Handoff snapshots. Under [Context and calls](../Workflows/Context-and-Calls.md), fetch linked brief, assignment, work-log and evidence sections only for missing, stale, contradictory or requested facts. Follow recorded paths rather than assuming a task layout.
2. Include checkpoint revision/freshness and unresolved interruption reasons when relevant. Inspect host execution status for recorded agents without starting/resuming production; [dispatch only bounded report preparation/review](../Workflows/spawn_sub_agent.md) authorized by this request. Checkpoints and terminal events do not establish acceptance.
3. Follow [status reporting](../Workflows/Reporting.md#status-board-reporting) and the [Status Board template](../Templates/Status-Board.md). Account for every in-scope task, including review/pending states. Separate recorded lifecycle from observed execution; completed means accepted. Derive next work from dependencies/readiness and report evidence gaps or contradictions without changing states.

## Present and save

Render the board in chat and save a timestamped Markdown snapshot under the resolved document root's existing reports location, or `Reports/` if none exists. Link snapshot and source records; add a dependency diagram only if it clarifies next tasks.
