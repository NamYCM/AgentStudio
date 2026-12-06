# Relocate Workflow Documents

Run directly on explicit invocation. Resolve the Studio root from this command's parent directory. This is standalone package maintenance; no Studio production workflow, Setup, PM intake or Orchestrator dispatch. Apply the rules below to the current repository. Ask only when consequential ambiguity blocks safe execution, or for publication approval.

## Execute

- Step 1: **Inventory.** Inspect the current repository, working-tree changes, role definitions, role extensions and every `Workflows/` Markdown document. Resolve references across the entire Studio repository, including Markdown links, fragments, inline paths, scripts and configuration. Build the role reachability and consumer graphs using [Workflow document path rule](#workflow-document-path-rule) and [Consolidation rule](#consolidation-rule). Complete when every workflow document has a recorded role set, unique consumer set and reading condition (unconditional, conditional or uncertain).
- Step 2: **Consolidate.** Apply the [Consolidation rule](#consolidation-rule) to a fixed point.

  **For each:** Eligible document
  - Step 1: Inline its complete content into its sole consumer at the appropriate section, adjust headings, preserve the order of instructions, and redirect references to the correct section or path. Rebase outgoing links and preserve conditional child references. Delete the source only after accounting for its content and every caller.
  - Step 2: Recompute both graphs after each merge.

  Complete when no eligible single-consumer document remains.
- Step 3: **Relocate.** Recompute role reachability from the consolidated repository and move each remaining workflow document to the path required by [Workflow document path rule](#workflow-document-path-rule). Keep filenames; resolve destination collisions before moving. Update incoming and outgoing references throughout the repository, including anchors, root-relative paths, hardcoded paths and links in moved documents. Remove empty workflow directories where applicable. Complete when every remaining workflow document occupies its derived path, with no duplicate or overwritten files.
- Step 4: **Verify.** Compare the final tree and diff against the initial inventory. Account for every original document as retained, relocated or consolidated; compare preserved instructions and normalized dependency relationships. Verify all affected references and fragments resolve, including from the relocated Studio root; search for stale paths and deleted-document references. Confirm every remaining document satisfies both rules and a second dry evaluation yields no changes. Run relevant existing checks unchanged.

  **If:** A check fails
  - Correct the affected change or report the unresolved blocker.

  Distinguish static checks from executed tests.
- Step 5: **Report and publish.** Report relocated paths, consolidated source/destination sections, retained single-consumer documents and reasons, before/after workflow counts, updated references, checks and limitations. Preserve unrelated changes.

  **If:** Changes exist
  - Ask the user whether to commit and push them to the identified branch/remote. Where only remote editing is available, prepare the proposed changes without updating the branch until approval.

    **If:** Approved
    - Commit only this operation's changes, push to the approved destination, and verify the remote revision.

    **Else if:** Declined
    - Retain local changes without pushing.

  **Else:**
  - Report a no-op.

## Workflow document path rule

Only `.md` documents within `Workflows/` may be relocated or consolidated. Keep other directories' documents in their existing locations; edit their contents only as necessary to inline an eligible workflow document or repair affected references.

**Role reachability:** Start from each actual global role definition in `Roles/` and its applicable role extensions. Follow direct and transitive document dependencies, including conditional reads, through documents outside `Workflows/` when they are part of that role's own instructions. Count a dependency only when the role is directed to read or follow it. Include conditional guides selected for the role by `Tools/Core/action_guides.py` and traverse their dependencies. `Tools/ActionGuide/` is fixed and outside relocation/consolidation scope. A delegated worker's required reading belongs to that worker's own role graph, not the parent role; stop at the delegation boundary. The generated recorded-worker spawn payload supplies `Workflows/AllWorker/Worker-Communication.md` for every non-Orchestrator role. `Workflows/AllWorker/Standalone-Worker-Communication.md` is a conditional read for workers dispatched as standalone helpers. Count these worker dependencies using the shared runtime guide paths in `Tools/Core/action_guides.py`, not as reads by the spawning parent. Preserve these independent delegated entry points. Mentions of another role's responsibilities, pointers sent to workers, and common command/Setup entry points do not independently establish role usage. Count each role once per reached document; handle cycles without infinite traversal. Derive role names from the current role filenames/catalog, not existing workflow folder names.

| Actual role set | Destination |
| --- | --- |
| Empty | `Workflows/<filename>.md` |
| One role A | `Workflows/A/<filename>.md` |
| Multiple roles A, B | `Workflows/A.B/<filename>.md` |
| Every actual role | `Workflows/AllRole/<filename>.md` |
| Every actual worker role (all roles except Orchestrator) | `Workflows/AllWorker/<filename>.md` |

Use exact role filename stems (including hyphens), sorted alphabetically, joined with `.`. Prefer `AllRole` when every role uses the document, otherwise use `AllWorker` when the role set equals all existing roles except Orchestrator. Derive the worker set from the actual roles; do not hardcode worker names. Use explicit role folders for other subsets. Preserve documents with no role dependency at the workflow root, including command-only and unused documents. Folder placement describes role reachability, not the number of consuming documents.

## Consolidation rule

**Consumer:** A distinct repository document or file that references a workflow document for use or navigation. Count all actual references across Roles, Workflows, Commands, Setup, README, Design, Templates, Extensions, Tools, scripts and configuration. Repeated references in one file count once. Resolve reference identity by canonical path, not filename alone; distinguish examples, unrelated same-name files and historical evidence from live references. Self-references do not establish an external consumer.

Inline a workflow document only when it has exactly one unique consumer, its reading is unconditional within that consumer's invocation scope, and the consumer can absorb its instructions without changing behavior or breaking selective reading. One consuming role is not one consuming document. Preserve documents with zero or multiple consumers, conditional or uncertain reading, and independent interfaces that cannot safely be inlined (for example, a path used programmatically). Preserve command-specific, event-specific, exception, recovery, and optional-stage reads when they are conditional relative to the consumer. If a document itself is always read, its conditional child links alone do not prevent inlining; preserve those child links and their triggers.

Token optimization takes priority over reducing file count. Keep conditional documents separate rather than loading their content prematurely. Resolve uncertainty from the actual instructions; preserve ambiguous candidates and report why. Preserve every instruction, condition, authority boundary, checkpoint, recovery behavior, and dependency target. Restrict edits to structure, necessary connecting text, headings and references. Do not duplicate content or invent new workflow logic.
