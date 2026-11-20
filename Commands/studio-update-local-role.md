# Update a local role supplement

## Assignment and execution

Resolve the studio root as `..` from this file. Read [Studio Workflow](../Workflows/Studio-Workflow.md), apply its [Setup gate](../Workflows/Studio-Workflow.md#setup-gate), and use [Role assignment](../Workflows/Role-Assignment.md). Follow their controller authority, tier, ownership, independent-review and recovery rules within this command's scope. Fresh PM intake applies only when entered through [Implement](studio-implement-task.md). User instructions take precedence.

## Check the role first

1. Resolve ID/unambiguous display name against the catalog. If unclear, show choices and ask; identify Orchestrator/PM as global-only.
2. **Unknown role: stop without writes.** Explain local updates cannot create roles; suggest [global-role update](studio-update-global-role.md), then rerun after creation. Do not switch commands or substitute roles automatically. Task specializations are not catalog roles; the user may explicitly target the existing parent for shared local rules.
3. **Orchestrator/PM: stop.** They permit no local supplements/overrides; suggest the global-role command.
4. For an eligible worker, establish requested changes and resolve document root from request/configuration. Ask only for remaining ambiguity, showing current rules when useful.

## Write only the local supplement

Read the original role sources and exact-name local file: bundled `Roles/Engineering.md` pairs with `<project-document-root>/LocalRoles/Engineering.md`. Use the catalog's filename; missing/unreadable catalog-to-source mapping blocks work.

- Keep role-rule writes inside resolved `LocalRoles/`. Check actual paths/existing links against redirection into the studio or elsewhere. Create folders/supplements only for confirmed existing worker roles; a supplement creates no role.
- Required delegation, review, checkpoint and assignment records follow the central workflow through the designated worker in authorized task-record locations; this does not broaden role-rule scope.
- Write requested additions/amendments and applicability, preserving unrelated local content. Reference global rules instead of duplicating them. For conflicts, identify the base clause and require explicit owner override authorization; existing authorization suffices. Record authorization/scope locally; leave unresolved conflicts unapplied.
- Global catalog/cards/workflow, project configuration and unrelated task logs remain outside the edit boundary. Report assignment rereads/reconciliation to the caller for normal workflow handling; preserve provenance.

## Verify and report

Verify exact source/filename pairing, local-only changed paths and authorized scope. Report role, resolved document root, edited supplement, effective changes and blocked changes.
