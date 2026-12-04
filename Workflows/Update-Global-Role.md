# Update a global studio role

## Identify the change

- Step 1: Resolve the role's ID/unambiguous display name and requested changes using the [role lookup](Orchestrator/Role-Lookup.md), [assignment criteria](Project-Manager/Role-Assignment.md) and affected rules.

  **If:** Unclear role or changes
  - Step 1: Show existing choices and ask only for missing information.

**If:** Existing role
- Step 1: Edit its authoritative source in place, retaining stable ID. Open the role source identified by the lookup for the requested role.

**Else if:** New role
- Step 1: Establish invocation conditions before writing, plus responsibilities, decision/escalation boundaries, inputs, outputs and verification. Ask for missing details; a title alone is insufficient.

## Apply the role contract

**If:** Creating or editing procedural instructions
- Step 1: Read and apply [Action guide format](../DocumentFormat/ActionGuideFormat.md).

- Step 1: Register new workers when applicable.

  **If:** New worker
  - Step 1: Create a bundled `Roles/` card following existing structure with explicit **When invoked**, unique stable ID and filename. Register the ID, display name, filename and local eligibility in `Tools/Core/role_registry.py` and the role lookup. Record the name, ID, selection criteria, collaborations and required reviews in the assignment catalog. Record any pre-dispatch tier condition in the lookup so it can be applied before the worker starts.
- Step 2: Update affected workflow stages, handoffs, authority boundaries and handbook references. Selection remains conditional. For existing roles, update the affected catalog, Python role registry, lookup and card entries together when invocation, collaboration or review conditions change. Keep detailed rules in authoritative sources, not task records.
- Step 3: Verify actual write paths and existing links stay within the studio package. Preserve unrelated roles/local supplements. Reconcile active assignments under workflow rule-change procedures: identify affected assignments/rereads while preserving provenance and paused state. Test-file edits require explicit request.

## Verify and report

Check unique catalog IDs, lookup paths, invocation, authority and affected callers; verify card/catalog agreement. Report role ID, changed files, selection conditions and unresolved ambiguity. This update installs no project commands. This maintenance command does not invoke production Setup; later skill maintenance requires explicit [Setup](../Setup.md).
