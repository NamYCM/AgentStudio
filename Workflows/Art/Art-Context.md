# Art context and assets

For a visual deliverable, use the current brief and approved owner decisions. This includes UI/UX, images, models, animation, VFX, visual feedback and procedural effects.

**If:** Visual direction, references, rights, production methods or tools are uncertain
- Follow [Art uncertainty routing](Art-Uncertainty.md).

## 1. Prepare context

- Step 1: Resolve the target project and single document root through [Get document root](../../Tools/CommonParameters/DocumentRoot.md). Use `<resolved-document-root>/ArtDoc/`, not a nearby project or task-local collection.
- Step 2: Read `ArtDoc/ReadMe.md`, `ArtStyle.md` and indexed guidance relevant to the task; reuse unchanged content already in context.
- Step 3: Bootstrap only missing `ReadMe.md`, `ArtStyle.md`, `Registry/` and `References/` using the [index](../../Templates/ArtDoc/ReadMe.md) and [style](../../Templates/ArtDoc/ArtStyle.md) templates. Preserve existing guidance. Create category JSON through the [registry tool](../../Tools/Art/README.md) when adding an approved entry; the [empty category template](../../Templates/ArtDoc/Registry-Category.json) documents the schema, not a category to copy.
- Step 4: Discover existing approved direction and relevant assets. Mark inferred style as proposed and resolve it with the owner before dependent final creation. Bootstrap only task-relevant context; do not invent style or backfill unrelated assets.

## 2. Find, inspect and choose

- Use [registry CLI](../../Tools/Art/README.md) to interact with database of created assets so that you can find the resource to reference, register new created resource, delete or replace the old resource,...
