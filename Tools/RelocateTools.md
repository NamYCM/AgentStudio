# Relocate Tools

- Step 1: Preview tool/guide relocation before writing. Run from any directory. Standalone maintenance: no AgentStudio Setup; a compatible Python interpreter is required only to execute the script.

  ```powershell
  python -B "<studio-root>/Tools/relocate_tools.py" --studio-root "<studio-root>"
  ```

- Step 2: Review the JSON result. It contains `moves`, `usage` (actual role stems inferred from links), and `overrides`. Review conditional reads, delegation boundaries, role extensions and non-link references against the current repository. The scanner traverses Python-selected action guides from the shared mapping; `Tools/ActionGuide/` is not relocated.

  **If:** Inference misses/overcounts actual role use
  - Step 1: Create a UTF-8 JSON object mapping tool IDs to exact role stems (empty array for no roles) and supply `--overrides "<path>"`.

  The folder rules use `AllRole` for every role and `AllWorker` for every role except Orchestrator (derived from current role documents); other subsets use sorted role names. Pinned tools retain their locations, including shared standalone command utilities and legacy tools. Internal modules are not exposed tools.

- Step 3: Save the complete reviewed preview JSON outside the package or in the authorized document root.
- Step 4: Apply it with:

  ```powershell
  python -B "<studio-root>/Tools/relocate_tools.py" --studio-root "<studio-root>" --apply "<preview-json-path>"
  ```

Apply recomputes the plan, rejects collisions/stale mappings and updates linked paths, root-relative references, the catalog and portable CLI wrapper imports. It does not commit/push or guarantee semantic discovery of arbitrary dynamic references.

- Step 5: Verify all references, run tests, check the diff, and rerun preview with the same overrides for a no-op. Report pinned/ambiguous tools and unresolved references.
