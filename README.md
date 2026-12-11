# AgentStudio

Execute Studio procedures only when the user explicitly asks to follow a command or a specific procedure. A command tag supplied as an instruction qualifies; mentioning, reading, reviewing or editing Studio files alone does not. Otherwise perform the requested work directly without activating Studio production, role assignment, delegation or Setup.

| Command | Use when |
|---|---|
| [Implement](Commands/studio-implement-task.md) | Start work on a new request or a change to existing work. |
| [Resume](Commands/studio-resume-task.md) | Continue an identified task from its recorded stage. |
| [Status](Commands/studio-check-status.md) | Request a snapshot of task status and evidence. |
| [Update global role](Commands/studio-update-global-role.md) | Add or revise a reusable Studio role. |
| [Update local role](Commands/studio-update-local-role.md) | Amend an existing worker role for one project. |
| [Maintain Studio](Commands/update-studio-workflow.md) | Change the reusable workflow package. |
| [Relocate tools](Commands/relocate-tools.md) | Preview and relocate tool/guide pairs by role usage; standalone. |
| [Relocate workflow documents](Commands/relocate-workflow-documents.md) | Consolidate and relocate workflow documents by usage; runs directly without Setup or production routing. |

Copy the whole Studio folder, including `Commands/`, for reuse. Project outputs use the [selected document root](Tools/CommonParameters/DocumentRoot.md). For manual installation or configuration of external skills, runtimes or optional Unity support, follow [Setup](Setup.md).

## Workflow engine

Python 3.10+ (standard library). See [JSON record layout](Tools/WorkflowRecords.md) for database hierarchy, ownership and lock recovery. Agents execute the returned NextAction string (nonzero exit means failure); a generic completion resumes the invoking guide. Machine-readable utility contracts retain their structured results. Follow tool guides instead of reading source. Python-selected procedures are under `Tools/ActionGuide/<RoleName>/`; the runtime and relocation scanner share `Tools/Core/action_guides.py`. Native host tools still spawn, send messages and wait. Run the [verification guide](Tools/WorkflowEngineTests.md) after package changes.
