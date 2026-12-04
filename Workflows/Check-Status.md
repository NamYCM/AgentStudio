# Check studio status

## Assemble an evidenced snapshot

- Step 1: Run [Get Status](../Tools/GetStatus.md) for the selected scope; use returned JSON record paths and current Status/Handoff references. Fetch linked brief, assignment, checkpoint, work-log and evidence sections only for missing, stale, contradictory or requested facts. Follow recorded paths rather than assuming a task layout.
- Step 2: Include checkpoint revision/freshness and unresolved interruption reasons when relevant. Inspect host execution status for recorded agents without starting/resuming production; [dispatch only bounded report preparation/review](Orchestrator/spawn_sub_agent.md#standalone-helpers) authorized by this request. Checkpoints and terminal events do not establish acceptance.
- Step 3: Follow [status reporting](Orchestrator/Status-Board-Reporting.md). Account for every in-scope task, including review/pending states. Separate recorded lifecycle from observed execution; completed means accepted. Derive next work from dependencies/readiness and report evidence gaps or contradictions without changing states.

## Run checkpoint

- Step 1: Save progress at meaningful boundaries.

  **If:** Interruption, unreliable context or change in task assignment
  - Step 1: Follow [Recovery](../Tools/ActionGuide/Orchestrator/Reconcile.md).

## Present and save

- Step 1: Render the board in chat and save a timestamped Markdown snapshot under the resolved document root's existing reports location, or `Reports/` if none exists.
- Step 2: Link snapshot and source records.

  **If:** A dependency diagram clarifies next tasks
  - Step 1: Add it.
