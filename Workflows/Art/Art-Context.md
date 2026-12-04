# Art context and assets

For a visual deliverable, use the current brief and approved owner decisions. This includes UI/UX, images, models, animation, VFX, visual feedback and procedural effects.

**If:** Visual direction, references, rights, production methods or tools are uncertain
- Step 1: Follow [Art uncertainty routing](Art-Uncertainty.md).

## 1. Prepare context

- Step 1: Resolve the target project and single document root through [Get document root](../../Tools/CommonParameters/DocumentRoot.md). Use `<resolved-document-root>/ArtDoc/`, not a nearby project or task-local collection.
- Step 2: Read `ArtDoc/ReadMe.md`, `ArtStyle.md` and indexed guidance relevant to the task; reuse unchanged content already in context.
- Step 3: Bootstrap only missing `ReadMe.md`, `ArtStyle.md`, `Registry/` and `References/` using the [index](../../Templates/ArtDoc/ReadMe.md) and [style](../../Templates/ArtDoc/ArtStyle.md) templates. Preserve existing guidance. Create category JSON through the [registry tool](../../Tools/Art/README.md) when adding an approved entry; the [empty category template](../../Templates/ArtDoc/Registry-Category.json) documents the schema, not a category to copy.
- Step 4: Discover existing approved direction and relevant assets. Mark inferred style as proposed and resolve it with the owner before dependent final creation. Bootstrap only task-relevant context; do not invent style or backfill unrelated assets.

Asset presence, filenames such as `final`, technical validation and peer approval do not establish human approval.

## 2. Find, inspect and choose

- Step 1: Read the category overview and search registry metadata by purpose, subject and visual requirements, across categories when useful. Reuse suitable categories; add descriptive categories only as needed and index their purpose and registry path. Categories have no fixed enum.
- Step 2: Open shortlisted reference images/previews and inspect the current project source. Check visual suitability, current approval, technical fit and reuse permission. For animation/VFX inspect motion, timing and readability; for models/procedural effects use suitable previews/captures alongside actual source paths.
- Step 3: Check registry coverage.

  **If:** Registry coverage is incomplete
  - Step 1: Search relevant project asset locations.

  Inspected unregistered assets may be reusable without being approved style references; an empty registry does not prove absence.
- Step 4: Prefer **reuse unchanged -> adapt existing -> create new** within the brief and approved direction. An explicit new-design request overrides this priority.
- Step 5: Before execution, record selected source/reference paths, the choice and a short rationale in the task record.

  **If:** No asset reference matches
  - Step 1: Record the search scope and absence of matches.

  Claim inspection or tool success only when observed.

## 3. Execute and record

- Step 1: Follow approved `ArtStyle.md` guidance and technical requirements. Pass selected actual reference images to generation/editing tools when supported.

  **If:** A required reference cannot be read or passed
  - Step 1: Report the limitation and ask the owner before dependent creation.

  A plausible image does not verify animation, model, shader or integration correctness.
- Step 2: Keep candidates in authorized task/project working locations outside `ArtDoc/References/`; production assets belong in authorized project asset locations. Preserve specified source/editable files, provenance and applicable engine asset identity/import metadata.
- Step 3: Save confirmed reusable direction in `ArtStyle.md`, category routing/links in `ReadMe.md`, and asset-specific purpose/reference guidance in registry entries. Keep proposals separate. Store task-only choices, exact approval evidence, uncertainty answers and verification in the task record; link approval sources from reusable guidance when needed. Replace conflicting superseded guidance consistently.
- Step 4: Obtain independent Art/UX review and technical/integration checks. Orchestrator accepts delivery. Only explicit human approval of an exact asset version or batch permits reference promotion/replacement; subsequent content changes require new approval.

## Registry contract

Before searching or mutating registries, read the [registry CLI](../../Tools/Art/README.md) for schema, commands and failure behavior. Use it for **every JSON mutation**; copying and integration are separate coordinated actions.

**If:** Execution is unavailable or validation fails
- Step 1: Investigate, escalate and leave registration pending; never hand-edit or reset malformed JSON.

- `source_path` uniquely identifies the project-relative working asset across categories; there is no `id`. Use forward slashes; case-only aliases are duplicates.
- ArtDoc-relative `reference_paths` under `References/` hold approved copies/previews. `reference_notes` identify the qualities to follow, not a requirement to copy every feature.
- The source is authoritative for the working asset; references preserve its approved appearance. `pending_source_change: true` means the changed source is unapproved. The retained reference may still guide style unless the owner withdraws it.
- For non-image assets, retain the actual model/clip/material/prefab/code at `source_path` and useful approved previews/captures under `References/<category>/`. Describe their relation to the source in notes. Copy only what the visual reference needs, not an entire dependency tree. One asset may have multiple previews; distinct sources need separate entries.

## 4. Synchronize approved references

- Step 1: Follow [4. Synchronize approved references](Synchronize-Approved-References.md).

## 5. Verify completion

- Step 1: Follow [5. Verify completion](Verify-Art-Completion.md).
