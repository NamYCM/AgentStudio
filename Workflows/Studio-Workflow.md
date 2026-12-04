# Agent Studio Workflow

## Explicit activation

Execute Studio procedures only when the user explicitly asks to follow a command or the Studio workflow. A tag supplied as an instruction to use a command qualifies; mentioning, reading, reviewing or editing Studio files alone does not. Otherwise perform the requested work directly without activating Studio production, role assignment, delegation or Setup.

User instructions take precedence. Resolve the Studio root as the parent of the invoked command’s directory, or of this workflow’s directory for direct invocation; reusable rules and tools stay inside it. Project output uses one [resolved document root](../Tools/CommonParameters/DocumentRoot.md). Source code/assets retain authorized project locations.

## Setup routing

Implement and Resume run the readiness tool in the Orchestrator's entry procedure. Status runs it in the route below. Maintenance does not invoke production Setup; verify a compatible interpreter only when executing a Python script.

Ordinary tasks do not recheck/update skills. Missing required skills block affected work pending manual Setup. Routine prose changes with unchanged setup contracts do not require setup refresh.

## Route the request

Use the intent named by the command. For direct workflow activation, use the requested operation and clarify an ambiguous target.

**If:** Implement or Resume
- Step 1: Read and follow [Orchestrator](../Roles/Orchestrator.md) with the request and its entry mode.

**Else if:** Status
- Step 1: Run [GetSetupGuideIfNecessary](../Tools/GetSetupGuideIfNecessary.md) and follow its result.
- Step 2: Follow [Check status](Check-Status.md).

**Else if:** Update global role
- Step 1: Follow [Update global role](Update-Global-Role.md).

**Else if:** Update local role
- Step 1: Follow [Update local role](Update-Local-Role.md).

**Else if:** Maintain Studio
- Step 1: Follow [Maintain Studio](Maintain-Studio.md).
