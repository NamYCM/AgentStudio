# Art context and assets

Use for every [Art](../Roles/Art.md) deliverable: UI/UX, images, models, animation, VFX, visual feedback and procedural effects. Follow the current brief and approved owner decisions. [Role assignment](Role-Assignment.md) governs dispatch and independent review; gameplay authority is unchanged.

For **every uncertainty**, follow [Art uncertainty routing](Role-Contracts.md#art-uncertainty-routing). Ask the owner, pause dependent work and continue independent work. This includes missing direction, conflicts, suitability, rights, production methods and unsupported tools/previews. Agent judgment or approval cannot replace the owner's answer.

## 1. Prepare context

1. Resolve the target project and single document root through [Records](Records.md): authorized explicit override, configured root, otherwise `<project-root>/AgentWorkspace/`. Use `<resolved-document-root>/ArtDoc/`, not a nearby project or task-local collection.
2. Read `ArtDoc/ReadMe.md`, `ArtStyle.md` and indexed guidance relevant to the task; reuse unchanged content already in context.
3. Bootstrap only missing `ReadMe.md`, `ArtStyle.md`, `Registry/` and `References/` using the [index](../Templates/ArtDoc/ReadMe.md) and [style](../Templates/ArtDoc/ArtStyle.md) templates. Preserve existing guidance. Create category JSON through the [registry tool](../Tools/Art/README.md) when adding an approved entry; the [empty category template](../Templates/ArtDoc/Registry-Category.json) documents the schema, not a category to copy.
4. Discover existing approved direction and relevant assets. Mark inferred style as proposed and resolve it with the owner before dependent final creation. Bootstrap only task-relevant context; do not invent style or backfill unrelated assets.

Asset presence, filenames such as `final`, technical validation and peer approval do not establish human approval.

## 2. Find, inspect and choose

1. Read the category overview and search registry metadata by purpose, subject and visual requirements, across categories when useful. Reuse suitable categories; add descriptive categories only as needed and index their purpose and registry path. Categories have no fixed enum.
2. Open shortlisted reference images/previews and inspect the current project source. Check visual suitability, current approval, technical fit and reuse permission. For animation/VFX inspect motion, timing and readability; for models/procedural effects use suitable previews/captures alongside actual source paths.
3. If registry coverage is incomplete, search relevant project asset locations. Inspected unregistered assets may be reusable without being approved style references; an empty registry does not prove absence.
4. Prefer **reuse unchanged -> adapt existing -> create new** within the brief and approved direction. An explicit new-design request overrides this priority.
5. Before execution, record selected source/reference paths, the choice and a short rationale in the task record. If no asset reference matches, record the search scope and absence of matches. Claim inspection or tool success only when observed.

## 3. Execute and record

- Follow approved `ArtStyle.md` guidance and technical requirements. Pass selected actual reference images to generation/editing tools when supported. If a required reference cannot be read or passed, report the limitation and ask the owner before dependent creation. A plausible image does not verify animation, model, shader or integration correctness.
- Keep candidates in authorized task/project working locations outside `ArtDoc/References/`; production assets belong in authorized project asset locations. Preserve specified source/editable files, provenance and applicable engine asset identity/import metadata.
- Save confirmed reusable direction in `ArtStyle.md`, category routing/links in `ReadMe.md`, and asset-specific purpose/reference guidance in registry entries. Keep proposals separate. Store task-only choices, exact approval evidence, uncertainty answers and verification in the task record; link approval sources from reusable guidance when needed. Replace conflicting superseded guidance consistently.
- Obtain independent Art/UX review and technical/integration checks under [Independent review](Independent-Review.md). Orchestrator accepts delivery. Only explicit human approval of an exact asset version or batch permits reference promotion/replacement; subsequent content changes require new approval.

## Registry contract

Before searching or mutating registries, read the [registry CLI](../Tools/Art/README.md) for schema, commands and failure behavior. Use it for **every JSON mutation**; copying and integration are separate coordinated actions. If execution is unavailable or validation fails, investigate, escalate and leave registration pending; never hand-edit or reset malformed JSON.

- `source_path` uniquely identifies the project-relative working asset across categories; there is no `id`. Use forward slashes; case-only aliases are duplicates.
- ArtDoc-relative `reference_paths` under `References/` hold approved copies/previews. `reference_notes` identify the qualities to follow, not a requirement to copy every feature.
- The source is authoritative for the working asset; references preserve its approved appearance. `pending_source_change: true` means the changed source is unapproved. The retained reference may still guide style unless the owner withdraws it.
- For non-image assets, retain the actual model/clip/material/prefab/code at `source_path` and useful approved previews/captures under `References/<category>/`. Describe their relation to the source in notes. Copy only what the visual reference needs, not an entire dependency tree. One asset may have multiple previews; distinct sources need separate entries.

## 4. Synchronize approved references

Use this table when adding references, changing sources, renaming, deleting or recovering interrupted work. One accountable writer coordinates affected categories and reference paths under [Ownership](Ownership-and-Editor.md). Atomic JSON replacement provides neither a cross-file transaction nor concurrent-writer protection. Checkpoint enough pending state to resume.

| Event | Required sequence |
|---|---|
| First owner-approved asset | Record exact approval; choose category; copy the approved image or prepare an approved faithful preview into `References/<category>/`; verify it; add entry; update category overview; validate. If registration fails, repair and retry; an unregistered copy does not confer approval. |
| Source content changes | Set `pending_source_change` before editing; retain the prior approved reference. Review the candidate and obtain owner approval of the exact replacement. Publish and verify replacement references, update metadata, clear the flag, then validate. Remove superseded copies only when authorized and unused by other entries. |
| Source-only rename | Perform the authorized rename through the project's asset workflow; update the exact old path with `update --new-source-path`. Preserve pending state and approval only if content is unchanged; validate. |
| Reference rename or category reassignment | Prepare destination copies first; save the full old entry and coordinate ownership. Update reference paths, or remove the old entry and add it to the new category. On failed addition, restore the saved entry through the tool. Keep the saved record until validation succeeds; only then remove authorized obsolete copies unused by other entries. |
| Authorized source deletion | Save the entry in the task checkpoint; delete the authorized source with its owner, remove the entry, and remove unshared corresponding references. Confirm paths and validate. Retain historical references only on explicit owner instruction, documenting purpose and source status rather than keeping a misleading live entry. |
| External change or interruption | Inspect source, approval evidence, references and JSON. Mark changed content pending; ask about uncertain versions/intent. Repair only the affected gap by restoring the last confirmed approved state or finishing the approved operation, then validate. Never infer approval, recreate deliberately deleted sources or automatically delete unmatched files. |

## 5. Verify completion

Inspect affected source/reference versions and run registry validation with read-only file checks. Confirm source existence unless deletion was authorized, intended approved reference versions, matching metadata, resolving paths, and no newly obsolete copies or duplicate entries. Compare source/reference state at the next Art task too: external edits are not tracked automatically.

Validation checks structure/existence, not changed bytes, file formats, visual correctness or approval. Missing files elsewhere do not authorize deleting unrelated entries. Report unresolved consistency issues instead of claiming completion.
