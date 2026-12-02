# Request to feature

## Intake

1. Scope the spec to the current request. For existing tasks, use referenced current artifacts and reuse approved coverage. Research the project facts needed to settle the request. For historical precedent, use the specific design decision that applies.
2. Run `grill-with-docs`. Using [Create Message](../../Tools/AllRole/CreateMessage.md), send Orchestrator one ready numbered question with its title, body, choices and recommended answer in ❓ / ➡️ format. Phrase it so “yes” accepts the recommendation. Retrieve the reply through [Get Message](../../Tools/AllRole/GetMessage.md) and use the answer to select the next question. Use the same notification mechanism for the intake summary and internal checkpoint decisions. When every decision is settled, send the summary for owner confirmation. Incorporate corrections before proceeding.
3. After confirmation, run `to-spec`, then `to-tickets`. Submit testing seams and the ticket breakdown to Orchestrator for internal decisions against the confirmed scope. Break initiatives into playable milestones and assessable outputs. Detail ready work and keep future work coarse. Isolate a blocking unknown as an investigation with a concrete output.
4. Use configured tracker and document destinations. Write one file per local ticket under the authorized document root. For an external tracker, link published artifacts in the local handoff. Use the ticket fields in the assignment catalog and the current PM handoff template for formatting. Link each ticket to its corresponding JSON record; submit ordered assignments using the PM role's plan tool.

Return to the PM role’s assignment and handoff steps.
