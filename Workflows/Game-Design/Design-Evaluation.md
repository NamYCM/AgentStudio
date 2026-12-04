# Design evaluation and maintenance

- Step 1: Compare an incoming feature with approved player goals and rules. Identify conflicts, integration points, dependencies and effects on existing systems before recommending an outcome.
- Step 2: Evaluate interactions, exploits, balance, player feedback and pacing. Propose concrete improvements with rationale and measurable criteria or playtest scenarios. Coordinate visual/UX, audio and implementation decisions with their owners.
- Step 3: Consider relevant market research.

  **If:** Comparable market games help resolve the question
  - Step 1: Research them. Cite evidence for claims and distinguish observed references, inspiration, proposals and approved rules. Research does not approve a rule.
- Step 4: GD has higher gameplay authority than PM and may update gameplay in the PM spec within approved intent. Settle routine undocumented details; route reserved human decisions through Orchestrator. Update authoritative originals within assigned authority and existing project update procedures, including affected glossary, summaries and dependency/criteria records as required.

  **If:** Authority is missing
  - Step 1: Send the proposed source change through Orchestrator to its owner and explicitly mark it pending.
- Step 5: Update only affected `GDDoc/` modules/stubs and routing entries. Check links, rule consistency and dependencies.

  **If:** Spec gameplay changes
  - Step 1: Pause affected work and send the changed spec to PM through Orchestrator.
  - Step 2: PM reconciles tickets, accountable/contributing roles, dependencies, criteria and reviews.
  - Step 3: Orchestrator verifies reconciliation before resuming affected work.

  Complete canonical updates before dependent implementation/acceptance; unresolved decisions/document changes stay pending.

Design reasoning supports a recommendation. Claims that fun or balance is validated require recorded playtest or other relevant evidence; name the scenario, measurement and limitations. Independent design-quality review and functional QA cover their respective criteria.
