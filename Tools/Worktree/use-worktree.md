---
name: agent-studio-use-worktree
toolName: use-worktree
description: "Assign a task to a managed worktree and optionally update its shared description."
---

# agent_studio_worktrees.use_worktree

Assign a task to a managed worktree and optionally update its shared description.

## Usage

With `AgentStudio/Tools/Worktree` on the Python import path and `docs` set to the document folder path:

```python
from agent_studio_worktrees import use_worktree

result = use_worktree(docs, "slot", "TASK-123", short_description="Update task flow", start_branch="main")
```

From PowerShell, with the variables in the [worktree usage guide](../agent-studio-worktrees.md#cli):

```powershell
& $studioPython $worktreeCli use-worktree --document-folder-path $studioDocs slot TASK-123 --start-branch main --short-description "Update task flow"
```

## Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `document_folder_path` | string or path-like object | Required | CLI `--document-folder-path`. Document folder containing the registry created by `setup`. |
| `worktree_name` | string | Required | Positional CLI argument. Name of the managed checkout. |
| `task_id` | string | Required | Positional CLI argument. Unique assignment across this registry. The first task ID must be a valid Git branch name. |
| `short_description` | string | `None` | CLI `--short-description`. Replaces the shared description when supplied. |
| `start_branch` | string | `None` | CLI `--start-branch`. Keyword-only in Python. Required for the first task, usually the caller’s current branch. Accepts a local or remote-tracking branch. |

## Output

Python returns a dictionary and the CLI prints the same data as a JSON object.

- `worktree-name` — Registered checkout name.
- `worktree-path` — Absolute path to the checkout.
- `working-task-id` — Array of assigned task IDs. An empty array means the worktree is free.
- `short-description` (optional) — Shared description of the assigned work.
- `status` — `available` when the managed checkout is present, or `missing` when Studio cannot identify it at the registered path.

## Notes

- A free worktree checks out the task branch. A new task branch starts at `start_branch`. Reusing a task branch merges the start branch with `--no-ff`. An already integrated start branch counts as success.
- A merge conflict aborts the merge and returns the worktree to its idle branch. Unrelated untracked files can stay in place during assignment.
- Additional tasks share the checked-out branch. Repeating the same assignment keeps one copy of the ID. Assigning it to another worktree raises `WorktreeError`.
- Run from a checkout of the configured Git repository. A missing registry raises `WorktreeError` and the CLI reports the expected config path.
