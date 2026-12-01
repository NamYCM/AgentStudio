# Agent Studio Workflow

## Explicit activation

Execute Studio procedures only when the user explicitly asks to follow a command or the Studio workflow. A tag supplied as an instruction to use a command qualifies; mentioning, reading, reviewing or editing Studio files alone does not. Otherwise perform the requested work directly without activating Studio production, role assignment, delegation or Setup.

User instructions take precedence. Resolve the Studio root as the parent of the invoked command’s directory, or of this workflow’s directory for direct invocation; reusable rules and tools stay inside it. Project output uses one resolved document root (explicit override, configured root, otherwise `<project-root>/AgentWorkspace/`). Source code/assets retain authorized project locations.

## Setup gate

1. Run [Get Setup Guide If Necessary](../Tools/GetSetupGuideIfNecessary.md) using resolved roots and actual host facts. If SETUP_REQUIRED, read the returned Setup guide and resolve the indicated issue under the existing authorization; preserve consent and verification. If READY, reuse setup without reading Setup.md.
2. Ordinary tasks do not recheck/update skills. Missing required skills block affected work pending manual Setup.
3. Routine prose changes with unchanged setup contracts do not require setup refresh. Maintenance/status keep their own scope and do not activate production.

## Route the request

Use the intent named by the command. For direct workflow activation, use the requested operation and clarify an ambiguous target.

- **Implement or Resume** — Read and follow [Orchestrator](../Roles/Orchestrator.md) with the request and its entry mode.
- **Status** — Follow [Check status](Check-Status.md).
- **Update global role** — Follow [Update global role](Update-Global-Role.md).
- **Update local role** — Follow [Update local role](Update-Local-Role.md).
- **Maintain Studio** — Follow [Maintain Studio](Maintain-Studio.md).
