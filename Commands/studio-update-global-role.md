# Update a global studio role

## Assignment and execution

Resolve the studio root as `..` from this file. Read [Studio Workflow](../Workflows/Studio-Workflow.md), apply its [Setup gate](../Workflows/Studio-Workflow.md#setup-gate), and use [Role assignment](../Workflows/Role-Assignment.md). Follow their controller authority, tier, ownership, independent-review and recovery rules within this command's scope. Fresh PM intake applies only when entered through [Implement](studio-implement-task.md). User instructions take precedence.

## Identify the change

Resolve the role's ID/unambiguous display name and requested changes against the catalog and affected rules. If unclear, show existing choices and ask only for missing information.

- **Existing role:** edit its authoritative source in place, retaining stable ID. Orchestrator lives in [Role contracts](../Workflows/Role-Contracts.md#controllers); global-only PM in [Project-Manager.md](../Roles/Project-Manager.md), ID `production.project-manager`.
- **New role:** establish invocation conditions before writing, plus responsibilities, decision/escalation boundaries, inputs, outputs and verification. Ask for missing details; a title alone is insufficient.

## Apply the role contract

1. For new workers, create a bundled `Roles/` card following existing structure with explicit **When invoked**, unique stable ID and filename. Register ID, display name, source, concise invocation conditions, collaborations and review ownership in `Workflows/Role-Assignment.md` so PM/Orchestrator can select without loading every card.
2. Update affected workflow stages, handoffs, authority boundaries and handbook references. Selection remains conditional. For existing roles, change catalog and card together when invocation, collaboration or review conditions change. Keep detailed rules in authoritative sources, not task records.
3. Verify actual write paths and existing links stay within the studio package. Preserve unrelated roles/local supplements. Reconcile active assignments under workflow rule-change procedures: identify affected assignments/rereads while preserving provenance and paused state. Test-file edits require explicit request.

## Verify and report

Check unique catalog IDs, source links, invocation, authority and affected callers; verify card/catalog agreement. Report role ID, changed files, selection conditions and unresolved ambiguity. This update installs no project commands. Later skill maintenance requires explicit [Setup](../Setup.md); initial/missing configuration uses the entry gate.
