# Check and Update Pre-cache Orchestrator

Run directly on explicit invocation. This is standalone package maintenance, not Studio production. Do not run Setup, production tools or dispatch workers. Update only the Documents list in [pre-cache-orchestrator-implement-task.md](pre-cache-orchestrator-implement-task.md).

## Scope

Start at [studio-implement-task.md](studio-implement-task.md). Trace the Orchestrator's initialization for a new request with complete Setup, compatible Python, available worker capacity and no failures. Include required reading through the first invocation of GetNextAction, but stop before executing its returned action.

Include only reusable documents required on that initialization path, once each, in first-use order. Include required common parameter guides. Exclude conditional Setup/repair reads, action guides selected by GetNextAction, subsequent events, worker-owned reads, optional references, runtime records and Python source. Python source may be inspected during this maintenance command to establish actual control flow; it is not a pre-cache document.

## Execute

- Step 1: Inspect the current entry command, applicable Orchestrator instructions, required tool guides and their dependencies. Trace actual successful continuations and Python-selected routing, not all reachable links. Resolve dependencies relative to their source files; distinguish required reads from mentions and delegated reads.
- Step 2: Derive the ordered unique document list from the current workflow, independently of the existing pre-cache list. Exclude uncertain reads and report why they could not be established as required.
- Step 3: Compare the derived list with the existing Documents list.

  **If:** The list differs
  - Replace only that list with the derived ordered Markdown links, relative to the pre-cache command. Preserve all other content.

- Step 4: Verify every listed file exists, every link resolves, the order matches first use, no duplicate or out-of-scope entries remain, and no other files were changed by this command.
- Step 5: Report the final ordered list, added and removed paths, any order changes, and any unresolved uncertainty. Report a no-op when the list already matches. Leave base-session refresh to the owner; do not run the pre-cache command.
