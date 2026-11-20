---
name: agent-studio-create-worktree
toolName: create-worktree
description: "Create a reusable linked Git checkout beside the main checkout."
---

# agent_studio_worktrees.create_worktree

Create a reusable linked Git checkout beside the main checkout.

## Usage

With `AgentStudio/Tools/Worktree` on the Python import path and `docs` set to the document folder path:

```python
from agent_studio_worktrees import create_worktree

result = create_worktree(docs, worktree_name="slot")
```

From PowerShell, with the variables in the [worktree usage guide](../agent-studio-worktrees.md#cli):

```powershell
& $studioPython $worktreeCli create-worktree --document-folder-path $studioDocs slot
```

## Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `document_folder_path` | string or path-like object | Required | CLI `--document-folder-path`. Document folder containing the registry created by `setup`. |
| `worktree_name` | string | `None` | Optional positional CLI argument. Omit to generate the lowest available `worktree-N`. |

## Output

Python returns a dictionary and the CLI prints the same data as a JSON object.

- `worktree-name` — Registered checkout name.
- `worktree-path` — Absolute path to the checkout.
- `working-task-id` — Array of assigned task IDs. An empty array means the worktree is free.
- `short-description` (optional) — Shared description of the assigned work.
- `status` — `available` when the managed checkout is present, or `missing` when Studio cannot identify it at the registered path.

## Notes

- Creates a branch named after the worktree from the invoking checkout’s `HEAD`. This branch is the worktree’s idle branch.
- A worktree name must be a valid branch and folder name. Allocation checks the registry, Git worktrees, local branches, and destination folders.
- The first successful creation binds the registry to the current Git repository.
- Run from a checkout of the configured Git repository. A missing registry raises `WorktreeError` and the CLI reports the expected config path.
