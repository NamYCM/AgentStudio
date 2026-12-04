# Write Engineer Doc

Use the feature index to locate relevant source. Verify current behavior in code.

## Location and structure

Use `<resolved-document-root>/EngineerDoc/`, resolving the project document root through [Get document root](../../Tools/CommonParameters/DocumentRoot.md). The default is `<project-root>/AgentWorkspace/EngineerDoc/`. Keep one shared set per project, separate from per-task records.

- `README.md`: master routing index, with one row per feature/system: name, one-line purpose, **read when** condition, and relative document link.
- `<feature-or-system>.md`: a concise map of one cohesive area. Use stable descriptive filenames; split by independently relevant subsystem when that makes selective reading easier.
- For large areas, the master may link to a small area index that routes to its parts. Every part must be reachable from the master; indexes contain routing information rather than repeated design explanations.

## Before coding

- Step 1: Check for the master index.

  **If:** Master index is present
  - Step 1: Read it and select documents by the task’s behavior, source area or interface; follow only relevant part/dependency links. Reuse unchanged documents already in the session context.
- Step 2: Read the selected documents to locate the relevant source. Inspect implementation, callers and tests as needed for the actual change; documentation does not replace that inspection. Expand to other areas only when the task or discovered dependencies require it.
**If:** Missing index, missing feature coverage or stale documentation
- Step 1: Continue with targeted source discovery; do not block work or require documentation backfill.
- Step 2: Ignore inaccurate guidance in favor of the code; repair affected documentation when completing that area’s implementation.

## After implementing, before handoff

- Step 1: Create or update documents for the areas implemented or changed, including affected interface/dependency descriptions.

  **If:** Folder or master index is absent
  - Step 1: Bootstrap the missing coverage.

  Keep coverage scoped to this work; existing unrelated systems need no backfill.
- Step 2: Describe the current design using the compact outline below. Include only details useful for deciding relevance or safely navigating the implementation.

  **If:** Existing document still accurately describes a small change
  - Step 1: Verify it rather than adding redundant text.
- Step 3: Add or revise master/area index entries when coverage, purpose, paths or reading conditions change. Remove obsolete descriptions and links for replaced or deleted parts.
- Step 4: Check that affected documents match the implementation, source paths/symbols exist, and index links resolve. In the normal handoff, identify the documentation paths updated or checked unchanged. Keep task progress and verification results in the existing task records.

## Feature document outline

Use short bullets and omit sections that add no useful information:

- **Purpose / read when:** what this area does and which tasks need it.
- **Code map:** key source paths and entry symbols, relative to the project root.
- **Flow:** brief execution or data flow, including state ownership where relevant.
- **Boundaries:** interfaces and relevant dependencies; link to other documents with a condition for reading them.
- **Constraints / reasons:** important invariants, non-obvious design choices and change hazards.
- **Verification:** relevant test locations or commands, when useful.

Keep detailed algorithms and API listings in source. Link deeper parts only when a distinct task needs them.
