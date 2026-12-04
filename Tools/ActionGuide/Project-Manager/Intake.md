# Request to feature

## Intake

- Step 1: Scope the spec to the current request.

  **If:** Existing task
  - Step 1: Use referenced current artifacts and reuse approved coverage.

  Research the project facts needed to settle the request. For historical precedent, use the specific design decision that applies.
- Step 2: Run `grill-with-docs`. Send all questions in the current round to Orchestrator in a single message using [CreateMessage](../../AllWorker/CreateMessage.md). Retrieve the answers through [GetMessage](../../AllRole/GetMessage.md) and continue following the skill. Use the same notification mechanism for the intake summary for owner confirmation and internal checkpoint decisions.
- Step 3: After confirmation, run `to-spec`, then `to-tickets`. Submit testing seams and the ticket breakdown to Orchestrator for internal decisions against the confirmed scope. Break initiatives into playable milestones and assessable outputs. Detail ready work and keep future work coarse. Isolate a blocking unknown as an investigation with a concrete output.
- Step 4: Use configured tracker and document destinations. Write one file per local ticket under the authorized document root.

  **If:** External tracker
  - Step 1: Link published artifacts in the local handoff.

  Use the ticket fields in the assignment catalog and the current PM handoff template for formatting. Link each ticket to its corresponding JSON record; submit ordered assignments using SubmitWorkPlan below.

## Assignment and handoff

- Step 1: Use [Role assignment](../../../Workflows/Project-Manager/Role-Assignment.md) to choose disciplines, deliverables, dependencies, ordered roles and independent reviews. Write canonical spec and ticket docs; link each ticket to its Ticket.json under the resolved document root. Use the [PM handoff](../../../Templates/PM-Handoff.md) for scope and provenance.
- Step 2: Run [Submit Work Plan](../../Project-Manager/SubmitWorkPlan.md) after confirmed scope and internal decisions; use returned record paths to complete Markdown links, then return generated notification. Verify coverage, blocker IDs, roles and criteria.

