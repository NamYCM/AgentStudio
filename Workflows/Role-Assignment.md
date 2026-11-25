# Role assignment

This is the authoritative compact routing catalog. PM uses this document to recommend roles and Orchestrator uses it to dispatch workers; they do not load every full role card. Workers read their assigned original card and eligible exact-name local supplement under the resolved document root; Orchestrator and PM are global-only. Detailed execution and escalation rules remain in those sources. See [Role contracts](Role-Contracts.md).

## Bounded defects

When existing design defines observable behavior, assign one engineer per independent defect and independent QA. For a code fix that restores an established appearance or behavior, Engineering implements the fix and QA verifies the visible result against the accepted direction. A character pausing between two clear movement steps belongs here. If investigation reveals an asset change or an open visual choice, PM updates the ticket under the Art criteria below and Orchestrator dispatches Art/UX. Add Game Design for unsettled gameplay and a separate test author or technical reviewer when a shared contract, architectural change or high-impact failure warrants it. Apply the catalog below to the decisions and deliverables selected.

## Required discipline assessment

For every task, briefly assess Game Design, Art/UX, Engineering, Audio, Narrative, Release and QA. Record selected roles with deliverables and mark unnecessary contributions with a short reason. Existing accepted contributions may satisfy a dependency if identified explicitly. Do not create empty assignments. Technical implementation does not substitute for creative ownership.

| Stable role ID | Select when / responsibility | Required collaboration and review | Original source |
|---|---|---|---|
| studio.orchestrator | Setup, fresh PM intake dispatch, delivery/review dispatch and scheduling, acceptance and owner decisions | Validates PM handoffs; returns incomplete role assignments to PM; alone dispatches delivery and accepts it | [Controller contract](Role-Contracts.md#controllers) |
| production.project-manager | Every Implement request: fresh `grill-with-docs` â†’ `to-spec` â†’ `to-tickets` intake with checkpoints; ticket/assignment reconciliation on follow-up | Global-only; may spawn bounded research workers; hands spec/tickets and accountable/contributing roles to Orchestrator; GD owns gameplay above PM; no delivery dispatch/scheduling/acceptance | [Project Manager](../Roles/Project-Manager.md) |
| production.producer | Product/business alignment, external milestones or release commitments | Owner, PM and Orchestrator for scheduling; independent peer review of authored deliverables | [Production](../Roles/Production.md) |
| design.game-design | New/changed features, mechanics, balance, player goals, progression or content behavior; conflicts, undocumented edge cases and gameplay clarification from any worker | Orchestrator routes questions and human decisions; GD may update spec gameplay, then PM reconciles affected tickets/assignments before Orchestrator resumes work; Engineering and QA consume canonical answers; Art/UX and Audio retain feedback ownership; independent design peer reviews quality, with evidence for fun/balance claims | [Game Design](../Roles/Game-Design.md) |
| art | Select when the task creates or updates an art asset, or requires a decision about how the game should look. Examples include character art, UI layout, animation poses, environment lighting and effects rendered in code. | Direction and visual review for new or changed visual decisions, including procedural/CSS effects without new artwork; [ArtDoc lookup and reuse workflow](Art-Context.md) before execution; every Art uncertainty goes to the owner through Orchestrator; Engineering implements code; independent Art/UX peer reviews quality; owner explicitly approves reference promotion | [Art](../Roles/Art.md) |
| engineering | Code, timing, interfaces, performance, build systems, technical integration; conditional High architecture assignment for new systems, substantial redesign or unresolved cross-component architecture; settled designs stay Medium | [Escalate blockers and out-of-scope decisions](Role-Contracts.md#engineering-uncertainty-routing) to the appropriate role; route newly discovered art work under the Art criteria above; GD for unclear gameplay; QA verifies behavior; High architecture requires independent technical review and controller acceptance before Medium resumes, per [architecture handoff](Engineering-Architecture.md) | [Engineering](../Roles/Engineering.md) |
| audio | Sound, music, audible feedback or synchronization changes | Art/UX and Engineering for audiovisual timing; independent audio peer review | [Audio](../Roles/Audio.md) |
| narrative | Story, dialogue, world text or localization-sensitive content | Game Design and Art/UX; independent narrative peer review | [Narrative](../Roles/Narrative.md) |
| qa | Functional, regression, accessibility and integrated acceptance criteria, including documented gameplay cases | Can prepare checks while delivery proceeds; request GD through assigning controller for unclear gameplay, pausing dependent checks; final reviewer must not author the assessed work or invent post-hoc criteria | [QA](../Roles/QA.md) |
| release | Packaging, distribution, deployment, platform compliance or support handoff | Engineering, QA and owner for public release; independent release verification | [Release](../Roles/Release.md) |

## Assign deliverables and parallel work

For Implement intake, PM splits the spec into assessable tickets and dependencies. Other authorized command assignments follow their own scope. Name one accountable role, contributing roles, files/assets, input/output contract, criteria, integration owner and independent reviewer per deliverable. For Implement delivery, Orchestrator returns incomplete assignments to PM. Orchestrator alone dispatches ready delivery/review workers. Workers reason about execution within their approved assignment.

Run independent ready work concurrently within host capacity and the maximum of three active workers, including PM, research workers and reviewers. Record a concrete dependency, shared-resource conflict or capacity constraint when otherwise independent work is serialized. Separate files alone do not prove independence: shared interface and creative decisions need agreement. Shared files have one writer at a time.

Example: Art/UX specifies board effects while Engineering extends playback timing against existing events. They agree on effect timing/parameters before dependent integration. QA prepares scenarios concurrently where capacity permits. Final visual and functional review follow implementation.

## Maintain this catalog

Adding, renaming or changing invocation conditions of a global role must update this table and its collaborations/review rules in the same change as the role source. The [global-role command](../Commands/studio-update-global-role.md) verifies both. Local supplements refine execution for existing roles; catalog-level routing changes belong to the global-role command.
