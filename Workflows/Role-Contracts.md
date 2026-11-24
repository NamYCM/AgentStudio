# Role contracts

## Controllers

1. Owner defines product intent and reserves major creative direction, material scope, spending, destructive actions and public release decisions.
2. Orchestrator alone dispatches/schedules delivery and review workers, coordinates dependencies and decides routine acceptance from independent evidence. Use [Role assignment](Role-Assignment.md) without loading every worker card.
3. [Project Manager](../Roles/Project-Manager.md), stable ID `production.project-manager`, handles every Implement request through fresh intake/spec/tickets under [Request to Feature](Request-to-Feature.md). PM may spawn bounded research workers and recommends roles; delivery spawning/scheduling and acceptance remain Orchestrator-owned.

Implement delivery workers execute approved assignments after the PM handoff. Standalone command assignments follow their own authorized scope. A worker may reason, investigate and adjust routine implementation within its brief; escalate unresolved intent, consequential changes and ownership conflicts. PM is not a substitute for a discipline owner.

## Engineering uncertainty routing

Engineering sends every uncertainty, including routine uncertainty, to Orchestrator with the concrete question, relevant evidence, alternatives and affected dependencies. That controller assigns the appropriate role using [Role assignment](Role-Assignment.md) and returns the resolved answer to Engineering. Pause only dependent work and continue independent work. Routine settled implementation choices remain Engineering-owned. The controller takes questions to the human only for existing reserved decisions under [Controllers](#controllers) and applicable role contracts; uncertainty alone does not add a human approval gate.

## Art uncertainty routing

Art raises every uncertainty, including routine details, to the human owner through Orchestrator with the concrete question, relevant references and affected work. Orchestrator may gather evidence from other roles but must not filter this down to major/reserved decisions or substitute an agent answer for the requested owner decision. Pause only dependent work; continue independent work. When Art works directly for the owner without a controller, it asks the owner directly. Record confirmed reusable guidance under the [Art context workflow](Art-Context.md). Owner approval of a specific asset/version or batch is required to promote or replace approved references; independent review and Orchestrator delivery acceptance do not substitute for that approval. Settled execution choices within approved guidance do not require repeated questions.

## Gameplay authority and clarification

Any worker with unclear gameplay asks Orchestrator to assign Game Design using the [Game Design workflow](Game-Design.md). Pause only dependent work and retain review independence; workers must not invent expected behavior or post-hoc acceptance criteria. Orchestrator supplies GD with the case, authoritative sources, ownership and affected dependencies. GD has higher gameplay authority than PM, resolves routine details within approved intent and may update gameplay in the spec. GD returns a cited canonical answer; required source updates precede dependent implementation/acceptance. If gameplay changes affect spec/tickets, pause affected work until PM reconciles tickets, accountable/contributing roles, dependencies, criteria and reviews, then Orchestrator verifies reconciliation and resumes it. Changes outside GD's document authority go through Orchestrator to the source owner and remain explicitly pending. Core mechanic, progression, economy or player-commitment changes, conflicting approved rules, consequential scope/direction and unresolved intent require a human decision through Orchestrator. Existing Art/UX, Audio and Engineering authority remains intact.

## Tier selection

When spawning a worker for this workflow, follow the [spawn guide](spawn_sub_agent.md). Every spawned worker, including PM, research workers and reviewers, defaults to the configured Medium model and reasoning effort. Setup retains High, Medium and Low mappings. Size or complexity alone does not change the tier. Engineering's [conditional architecture assignment](Engineering-Architecture.md) is an explicit High exception when architectural design is needed; implementation of settled designs stays Medium.

A specific applicable role rule or explicit owner instruction may request High or Low. Record that rule and purpose, validate the configured model/effort against actual host dispatch controls, then dispatch using supported explicit controls. A tier label in a prompt is not model selection. Missing mappings/controls require a configuration or substitute decision; do not silently downgrade. Until such a rule exists, use Medium. Current Orchestrator retains its actual host model.

## Role sources

The authoritative catalog and invocation conditions are in [Role assignment](Role-Assignment.md). Each eligible worker reads its own original role source and the exact same filename under `<project-document-root>/LocalRoles/` before substantive work. An absent local supplement means base rules only; unreadable required sources block that assignment. Orchestrator and PM are global-only; PM reads [its original role card](../Roles/Project-Manager.md) and has no local supplement. Do not import another role's instructions or search alternate roots.

Record source paths and read acknowledgement in the assignment; reuse unchanged sources still in context and reread changed or missing sources. Preserve historical provenance. Conflicts require an explicit owner override or resolution before affected work. Specializations state parent role, competence, scope and any additional source, without inventing a role card.

## Assignment and review

An Implement delivery assignment links its spec/ticket and identifies accountable/contributing roles. Every assignment identifies task, role, agent/session, configured tier/model/effort, observed values or unavailable, setup revision, deliverable, ownership, dependencies, acceptance criteria and reviewer. For Implement delivery, Orchestrator returns incomplete role assignments to PM before dispatch. Same-role follow-ups reuse valid context. Transfer ownership only after the outgoing worker stops; preserve authorship and failed-review history.

Use distinct independent reviewers who did not author the assessed deliverable. QA covers functional behavior; independent discipline peers cover creative/technical quality. An authoring Art agent can guide integration but cannot independently accept its own visual direction. Orchestrator accepts only with required criterion-level evidence. See [Independent review](Independent-Review.md).

## Maintaining roles

Global role additions and invocation changes update both the original role card and [Role assignment](Role-Assignment.md), including stable ID, selection triggers, collaborations and reviewer needs. Local-role updates are limited to existing worker roles and exact-name supplements. Neither local updates nor routine dispatch change controller authority. Reconcile affected active assignments without rewriting history or resuming paused work.

## Task helpers

1. A role agent may [spawn helper agents](spawn_sub_agent.md) to work within its assigned task. The parent retains responsibility for their outputs; helpers inherit task scope, configured tiers, worker-capacity limits and ownership rules.
2. IF delegation supports the current assignment, the role agent may dispatch helpers; ELSE IF it assigns a delivery task to a role agent, route it through Orchestrator. Orchestrator alone dispatches and schedules delivery/review roles and accepts delivery.
3. Helper work does not replace required independent review. Internal repair rounds remain separate from independent QA rejection counts.

