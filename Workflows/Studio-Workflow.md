# Agent Studio Workflow

## Explicit activation

Execute Studio procedures only when the user explicitly asks to follow a command or the Studio workflow. A tag supplied as an instruction to use a command qualifies; mentioning, reading, reviewing or editing Studio files alone does not. Otherwise perform the requested work directly without activating Studio production, role assignment, delegation or Setup.

User instructions take precedence. Resolve this portable studio from the explicitly invoked command; reusable rules and tools stay inside it. Project output uses one resolved document root (explicit override, configured root, otherwise `<project-root>/AgentWorkspace/`). Source code/assets retain authorized project locations.

## Setup gate

1. Before dispatch, validate [Setup](../Setup.md) roots, command inventory, approved High/Medium/Low mappings and actual host controls.
2. If initial setup or required configuration is missing, the operational command authorizes Setup automatically. Retain approved choices and ask only for missing configuration. Setup installs all declared upstream skills and runs their setup skill; an older setup record receives the one-time skill migration defined there. Setup never resumes paused work.
3. Else reuse valid setup. Ordinary tasks do not recheck/update skills. If a required skill is unavailable during use, block affected work pending manual Setup; do not skip it or reinstall it in the task.
4. For the actual Codex host only, a missing `codexEventWake` record or pending approved wake setup invokes only the affected [Setup stage](../Setup.md#1a-optional-codex-event-driven-waiting). Preserve other valid configuration. Do not repeat declined/unsupported choices in ordinary commands. Enable native wake only after recorded live verification in compatible root normal-mode host. Known host/version/config changes require affected verification; non-Codex hosts skip this stage.
5. Routine prose changes with unchanged setup contracts do not require setup refresh. Maintenance/status keep their own scope and do not activate production.

## Delivery

1. Every request through [Implement](../Commands/studio-implement-task.md) enters a fresh [PM](../Roles/Project-Manager.md) under [Request to Feature](Request-to-Feature.md): `grill-with-docs` → `to-spec` → `to-tickets`. Pass only the current request, required instructions and source references; exclude prior conversation.
2. PM may spawn bounded research workers and supplies linked spec/tickets with accountable/contributing roles, dependencies and reviews. PM does not spawn delivery. Orchestrator checks the [PM handoff](../Templates/PM-Handoff.md) and returns incomplete assignments to PM.
3. Orchestrator alone dispatches/schedules ready delivery and review workers using configured Medium by default under [Role contracts](Role-Contracts.md). A specific role rule or owner instruction may request another configured tier. For qualifying Engineering architecture requests, use the [High design and Medium implementation handoff](Engineering-Architecture.md); this conditional design deliverable is not a universal planning stage. Workers load their own global and exact local role sources.
4. Follow [ticket dispatch](Production.md#ticket-dispatch) to run ready tickets in parallel and their assigned roles in sequence.
5. Workers deliver, verify and save meaningful progress under [Records](Records.md) and [Recovery](Recovery-and-Handoffs.md). GD owns gameplay judgment above PM and may update spec gameplay. Pause affected work until PM reconciles tickets/assignments and Orchestrator resumes it.
6. Obtain [independent review](Independent-Review.md), correct failures and let Orchestrator accept only when required criteria pass. Ask the owner for reserved decisions and every Art uncertainty under [Art uncertainty routing](Role-Contracts.md#art-uncertainty-routing); reference promotion also requires explicit owner approval.
7. Immediately before marking an accepted task Done, the Orchestrator follows the [merge guide](merge-guide.md).
8. Report outcome, evidence, limitations and next action using [Reporting](Reporting.md).

Honor scoped pause/stop/cancel immediately and preserve recoverable state. Missing capability blocks only affected work; see [Missing capabilities](Missing-Capabilities.md). Shared editor/file access follows [Ownership](Ownership-and-Editor.md).

Standalone resume, status and maintenance do not start fresh PM intake unless invoked through Implement.

## Entry points

[Implement](../Commands/studio-implement-task.md), [resume](../Commands/studio-resume-task.md), [status](../Commands/studio-check-status.md), [global role](../Commands/studio-update-global-role.md), [local role](../Commands/studio-update-local-role.md), [maintain studio](../Commands/update-studio-workflow.md).
