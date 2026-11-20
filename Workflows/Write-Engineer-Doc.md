# Write Engineer Doc

Engineering uses these documents as a compact map of the current code: enough to decide whether a system relates to the task and where to inspect further. Source code remains authoritative.

## Location and structure

Use `<resolved-document-root>/EngineerDoc/`, resolving the project document root through [Records](Records.md). The default is `<project-root>/AgentWorkspace/EngineerDoc/`. Keep one shared set per project, separate from per-task records.

- `README.md`: master routing index, with one row per feature/system: name, one-line purpose, **read when** condition, and relative document link.
- `<feature-or-system>.md`: a concise map of one cohesive area. Use stable descriptive filenames; split by independently relevant subsystem when that makes selective reading easier.
- For large areas, the master may link to a small area index that routes to its parts. Every part must be reachable from the master; indexes contain routing information rather than repeated design explanations.

## Before coding

1. Check for the master index. If present, read it and select documents by the task’s behavior, source area or interface; follow only relevant part/dependency links. Reuse unchanged documents already in the session context.
2. Read the selected documents to locate the relevant source. Inspect implementation, callers and tests as needed for the actual change; documentation does not replace that inspection. Expand to other areas only when the task or discovered dependencies require it.
3. Missing index, missing feature coverage or stale documentation does not block work or require a documentation backfill. Continue with targeted source discovery. Ignore inaccurate guidance in favor of the code; repair affected documentation when completing that area’s implementation.

## After implementing, before handoff

1. Create or update documents for the areas implemented or changed, including affected interface/dependency descriptions. Bootstrap the folder and master index if absent. Keep coverage scoped to this work; existing unrelated systems need no backfill.
2. Describe the current design using the compact outline below. Include only details useful for deciding relevance or safely navigating the implementation. If the existing document still accurately describes a small change, verify it rather than adding redundant text.
3. Add or revise master/area index entries when coverage, purpose, paths or reading conditions change. Remove obsolete descriptions and links for replaced or deleted parts. Coordinate ownership before editing a shared index under [Ownership](Ownership-and-Editor.md).
4. Check that affected documents match the implementation, source paths/symbols exist, and index links resolve. In the normal handoff, identify the documentation paths updated or checked unchanged. Keep task progress and verification results in the existing task records.

## Feature document outline

Use short bullets and omit sections that add no useful information:

- **Purpose / read when:** what this area does and which tasks need it.
- **Code map:** key source paths and entry symbols, relative to the project root.
- **Flow:** brief execution or data flow, including state ownership where relevant.
- **Boundaries:** interfaces and relevant dependencies; link to other documents with a condition for reading them.
- **Constraints / reasons:** important invariants, non-obvious design choices and change hazards.
- **Verification:** relevant test locations or commands, when useful.

Length follows the system: use the shortest explanation that gives a useful overview, with no fixed word quota. Keep detailed algorithms, exhaustive API listings and code walkthroughs in the source. Link to deeper parts only when they help a distinct task; each document should let an Engineer quickly decide to inspect the code or move on. Maintain current design rather than accumulating task history or duplicating other documents.
