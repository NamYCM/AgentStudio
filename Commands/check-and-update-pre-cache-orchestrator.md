# Check and Update Pre-cache Orchestrator

Standalone maintenance. Do not execute Studio production procedures or the pre-cache command.

## Scope

Trace a new [Implement request](studio-implement-task.md) with complete Setup, compatible Python, available worker capacity and no failures, through the first GetNextAction invocation but not its returned action.

Include required reusable Orchestrator documents, including common parameter guides, once each in first-use order. Exclude conditional reads, delegated worker documents, Python source and runtime records.

## Execute

- Step 1: Trace Markdown dependencies and Python control flow to derive the ordered list. Exclude uncertain reads and report them.
- Step 2: Compare with the Documents list in [pre-cache-orchestrator-implement-task.md](pre-cache-orchestrator-implement-task.md). Update only that list when needed, using links relative to the command.
- Step 3: Verify links, order, uniqueness and scope. Report the final list, additions, removals, order changes and unresolved uncertainty, or a no-op.
