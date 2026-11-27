# Agent Studio Workflow

## Explicit activation

Execute Studio procedures only when the user explicitly asks to follow a command or the Studio workflow. A tag supplied as an instruction to use a command qualifies; mentioning, reading, reviewing or editing Studio files alone does not. Otherwise perform the requested work directly without activating Studio production, role assignment, delegation or Setup.

User instructions take precedence. Resolve the Studio root as the parent of the invoked command’s directory, or of this workflow’s directory for direct invocation; reusable rules and tools stay inside it. Project output uses one resolved document root (explicit override, configured root, otherwise `<project-root>/AgentWorkspace/`). Source code/assets retain authorized project locations.

## Setup gate

1. Check the setup record at `<document-root>/Studio/Setup.json` against the resolved roots, command inventory, approved High/Medium/Low mappings and actual host controls.
2. If initial setup or required configuration is missing, run [Setup](../Setup.md) under the command’s existing authorization. Retain approved choices and ask only for missing configuration. Apply the one-time skill migration there to older records that require it.
3. Else reuse valid setup. Ordinary tasks do not recheck/update skills. If a required skill is unavailable during use, block affected work pending manual Setup; do not skip it or reinstall it in the task.
4. Routine prose changes with unchanged setup contracts do not require setup refresh. Maintenance/status keep their own scope and do not activate production.

## Route the request

Use the intent named by the command. For direct workflow activation, use the requested operation and clarify an ambiguous target.

- **Implement or Resume** — Read and follow [Orchestrator](../Roles/Orchestrator.md) with the request and its entry mode.
- **Status** — Follow [Check status](Check-Status.md).
- **Update global role** — Follow [Update global role](Update-Global-Role.md).
- **Update local role** — Follow [Update local role](Update-Local-Role.md).
- **Maintain Studio** — Follow [Maintain Studio](Maintain-Studio.md).
