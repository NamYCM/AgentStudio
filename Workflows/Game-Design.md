# Game Design workflow

Use for feature evaluation, gameplay changes and clarification. [Role contracts](Role-Contracts.md#gameplay-authority-and-clarification) defines shared authority and controller routing; the [GD role](../Roles/Game-Design.md) owns design judgment.

## Source map and reading

Maintain one persistent `<resolved-document-root>/GDDoc/` per project using [Records](Records.md) root precedence: explicit authorized override, configured root, then `<project-root>/AgentWorkspace/`. Keep it separate from task records; a new task reuses it.

- `README.md` is the master routing index: feature/area, purpose, **read when**, document link and relevant dependencies with reading conditions. Small area indexes may route larger topics; every part remains reachable from the master.
- Use modular feature, mechanic, balance or other cohesive documents only as the assigned task needs them. Bootstrap the folder/index and affected coverage during GD work if absent; avoid exhaustive upfront backfill of unrelated areas.
- If authoritative feature documentation already exists anywhere, create a `GDDoc/` feature stub containing **only link(s)** to those originals, without copied explanations or rules. Put routing metadata in the index. Read the linked originals; a stub does not replace their authority. Preserve project-specific source precedence and update procedures.
- For an area without existing authoritative coverage, write scoped canonical design in its module within assigned authority. If the authoritative PM spec completely covers the area, use a link-only stub to that spec instead. Keep current rules separate from proposals, research and task history. Indexes route readers rather than repeat rule explanations.

Before evaluating or answering, read the index if present, the relevant modules or linked originals, and dependencies needed for this case. Follow project-required design entry points, glossary and update rules. Missing coverage calls for targeted source discovery and scoped documentation, not assumed gameplay or unrelated backfill. Reuse unchanged sources still in context.

## Evaluate and maintain

1. Compare an incoming feature with approved player goals and rules. Identify conflicts, integration points, dependencies and effects on existing systems before recommending an outcome.
2. Evaluate interactions, exploits, balance, player feedback and pacing. Propose concrete improvements with rationale and measurable criteria or playtest scenarios. Coordinate visual/UX, audio and implementation decisions with their owners.
3. Research comparable market games when it helps resolve the question. Cite evidence for claims and distinguish observed references, inspiration, proposals and approved rules. Research does not approve a rule.
4. GD has higher gameplay authority than PM and may update gameplay in the PM spec within approved intent. Settle routine undocumented details; route reserved human decisions through Orchestrator. Update authoritative originals within assigned ownership and existing project update procedures, including affected glossary, summaries and dependency/criteria records as required. If authority is missing, send the proposed source change through Orchestrator to its owner and explicitly mark it pending.
5. Update only affected `GDDoc/` modules/stubs and routing entries. Check links, rule consistency and dependencies. If spec gameplay changes, pause affected work and send the changed spec to PM through Orchestrator. PM reconciles tickets, accountable/contributing roles, dependencies, criteria and reviews; Orchestrator verifies reconciliation before resuming affected work. Complete canonical updates before dependent implementation/acceptance; unresolved decisions/document changes stay pending.

Design reasoning supports a recommendation. Claims that fun or balance is validated require recorded playtest or other relevant evidence; name the scenario, measurement and limitations. Independent design-quality review and functional QA cover their respective criteria.

## Clarification handoff

Any worker sends Orchestrator the case, unclear rule, source links and dependent work. Orchestrator assigns GD; unrelated ready work continues. GD's answer cites authoritative rules and states expected case behavior, rationale, affected dependencies/criteria and documentation updated or pending. Orchestrator routes out-of-authority changes and human decisions to their owners, obtains PM reconciliation when spec/tickets change, then returns the resolved sources/criteria to consumers before resuming affected work. Engineering and QA use that canonical answer without inventing behavior or retrofitting acceptance criteria to the submission; QA remains independent.
