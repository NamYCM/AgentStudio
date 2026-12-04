# Update a local role supplement

## Check the role first

- Step 1: Resolve ID/unambiguous display name using the [role lookup](Orchestrator/Role-Lookup.md). If unclear, show choices and ask; identify Orchestrator/PM as global-only.
- Step 2: Check eligibility.

  **If:** Unknown role
  - Step 1: Stop without writes. Explain local updates cannot create roles; suggest the global-role command, then rerun after creation. Do not switch commands or substitute roles automatically. Task specializations are not catalog roles; the user may explicitly target the existing parent for shared local rules.

  **Else if:** Orchestrator/PM
  - Step 1: Stop. They permit no local supplements/overrides; suggest the global-role command.

  **Else if:** Eligible worker
  - Step 1: Establish requested changes and resolve [document root](../Tools/CommonParameters/DocumentRoot.md) from request/configuration. Ask only for remaining ambiguity, showing current rules when useful.

## Write only the local supplement

- Step 1: Read the selected global source and its exact-name local supplement if present. A missing or unreadable mapping blocks work.

  **If:** Creating or editing procedural instructions
  - Step 1: Read and apply [Action guide format](../DocumentFormat/ActionGuideFormat.md).

- Keep role-rule writes inside resolved `LocalRoles/`. Check actual paths/existing links against redirection into the studio or elsewhere. Create folders/supplements only for confirmed existing worker roles; a supplement creates no role.
- Required delegation, review, checkpoint and assignment records follow the central workflow through the designated worker in authorized task-record locations; this does not broaden role-rule scope.
- Write requested additions/amendments and applicability, preserving unrelated local content. Reference global rules instead of duplicating them. For conflicts, identify the base clause and require explicit owner override authorization; existing authorization suffices. Record authorization/scope locally; leave unresolved conflicts unapplied.
- Global catalog/cards/workflow, project configuration and unrelated task logs remain outside the edit boundary. Report assignment rereads/reconciliation to the caller for normal workflow handling; preserve provenance.

## Verify and report

Verify exact source/filename pairing, local-only changed paths and authorized scope. Report role, resolved document root, edited supplement, effective changes and blocked changes.
