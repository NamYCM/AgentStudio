# Relocate Tools

Standalone package maintenance; run only on explicit invocation. No Setup, PM or Studio production workflow. Verify Python 3.10+ only if running the relocation script; direct repository maintenance does not require a local interpreter.

- Step 1: Resolve Studio root, inspect current tree/unrelated changes and run [Relocate Tools](../Tools/RelocateTools.md) in preview mode.
- Step 2: Review actual role reachability using the [workflow document path rule](relocate-workflow-documents.md#workflow-document-path-rule). Use the same folder naming rule under `Tools/`, including `AllRole` and `AllWorker`. Follow only instructions a role reads, including conditional reads; stop at delegated worker boundaries. Resolve ambiguous or missed links with explicit usage overrides. Traverse runtime-selected guides according to `Tools/Core/action_guides.py`; keep `Tools/ActionGuide/` fixed. Keep each executable and its independent usage guide together; never inline a tool guide. Internal modules stay in Tools/Core.
- Step 3: Apply the reviewed preview using the same guide. Fix all affected references/imports across the package; preserve standalone and conditional semantics. Preserve pinned tool locations, including command-level utilities and legacy tools with nonportable contracts.
- Step 4: Verify file inventory, links, imports, tests and second preview (no-op with same overrides). Preserve unrelated changes and report exceptions.
- Step 5: Report changes, tests, limitations and ask whether to commit/push to the identified branch.

  **If:** Approved
  - Step 1: Publish.
