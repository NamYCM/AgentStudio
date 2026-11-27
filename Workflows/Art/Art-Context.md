# Art context and assets

For a visual deliverable, use the current brief and approved owner decisions. This includes UI/UX, images, models, animation, VFX, visual feedback and procedural effects.

When visual direction, references, rights, production methods or tools are uncertain, follow [Art uncertainty routing](Art-Uncertainty.md).

## 1. Prepare context

1. Resolve the target project and single document root through [Get document root](../Art.Engineering.Game-Design.Orchestrator.QA/Get-Document-Root.md): authorized explicit override, configured root, otherwise `<project-root>/AgentWorkspace/`. Use `<resolved-document-root>/ArtDoc/`, not a nearby project or task-local collection.
2. Read `ArtDoc/ReadMe.md`, `ArtStyle.md` and indexed guidance relevant to the task; reuse unchanged content already in context.
3. Bootstrap only missing `ReadMe.md`, `ArtStyle.md`, `Registry/` and `References/` using the [index](../../Templates/ArtDoc/ReadMe.md) and [style](../../Templates/ArtDoc/ArtStyle.md) templates. Preserve existing guidance. Create category JSON through the [registry tool](../../Tools/Art/README.md) when adding an approved entry; the [empty category template](../../Templates/ArtDoc/Registry-Category.json) documents the schema, not a category to copy.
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
- Obtain independent Art/UX review and technical/integration checks under [Independent review](#independent-review). Orchestrator accepts delivery. Only explicit human approval of an exact asset version or batch permits reference promotion/replacement; subsequent content changes require new approval.

## Independent review

Every delivery needs distinct independent review. The reviewer must be independent of the artifact’s author across sessions.

Use the ticket’s review assignments. QA covers functional, regression and integration criteria. Assigned discipline peers assess visual, audio, design or technical quality.

Identify brief/version, candidate revision, authors and reviewer independence. When a historical decision bears on a criterion, use the cited decision and current candidate. For each acceptance criterion record pass/fail/unverified, reproducible check and evidence. Do not invent criteria after submission. Record authority separately from recorder.

### Review verdict

Follow [Review verdict](../Art.Orchestrator/Review-Verdict.md).

### Review failures and escalation

Follow [Review failures and escalation](../Art.Orchestrator.QA/Review-Failures-and-Escalation.md).

### Could not reproduce

Engineering exercises the reported conditions with an observation capable of detecting the symptom. Independent QA confirms the outcome through the affected entry point. If both checks pass, Orchestrator may close the investigation as **could not reproduce**. Record environment, steps, observations and reopening evidence on the ticket. A failed setup or missing observation leaves verification open. Continue when a distinct evidence-backed hypothesis or new reproduction warrants another run.

## Registry contract

Before searching or mutating registries, read the [registry CLI](../../Tools/Art/README.md) for schema, commands and failure behavior. Use it for **every JSON mutation**; copying and integration are separate coordinated actions. If execution is unavailable or validation fails, investigate, escalate and leave registration pending; never hand-edit or reset malformed JSON.

- `source_path` uniquely identifies the project-relative working asset across categories; there is no `id`. Use forward slashes; case-only aliases are duplicates.
- ArtDoc-relative `reference_paths` under `References/` hold approved copies/previews. `reference_notes` identify the qualities to follow, not a requirement to copy every feature.
- The source is authoritative for the working asset; references preserve its approved appearance. `pending_source_change: true` means the changed source is unapproved. The retained reference may still guide style unless the owner withdraws it.
- For non-image assets, retain the actual model/clip/material/prefab/code at `source_path` and useful approved previews/captures under `References/<category>/`. Describe their relation to the source in notes. Copy only what the visual reference needs, not an entire dependency tree. One asset may have multiple previews; distinct sources need separate entries.

## 4. Synchronize approved references

Follow [4. Synchronize approved references](Synchronize-Approved-References.md).

## 5. Verify completion

Follow [5. Verify completion](Verify-Art-Completion.md).
