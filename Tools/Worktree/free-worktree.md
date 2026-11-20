---
name: agent-studio-free-worktree
toolName: free-worktree
description: "Release one assigned task from a managed worktree."
---

# agent_studio_worktrees.free_worktree

Release one assigned task from a managed worktree.

## Usage

With `AgentStudio/Tools/Worktree` on the Python import path and `docs` set to the document folder path:

```python
from agent_studio_worktrees import free_worktree

result = free_worktree(docs, "slot", "TASK-123")
```

From PowerShell, with the variables in the [worktree usage guide](../agent-studio-worktrees.md#cli):

```powershell
& $studioPython $worktreeCli free-worktree --document-folder-path $studioDocs slot TASK-123
```

## Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `document_folder_path` | string or path-like object | Required | CLI `--document-folder-path`. Document folder containing the registry created by `setup`. |
| `worktree_name` | string | Required | Positional CLI argument. Name of the worktree holding the assignment. |
| `task_id` | string | Required | Positional CLI argument. Exact ID of the task to release. |

## Output

Python returns a dictionary and the CLI prints the same data as a JSON object.

- `worktree-name` — Registered checkout name.
- `worktree-path` — Absolute path to the checkout.
- `working-task-id` — Array of assigned task IDs. An empty array means the worktree is free.
- `short-description` (optional) — Shared description of the assigned work.
- `status` — `available` when the managed checkout is present, or `missing` when Studio cannot identify it at the registered path.

## Notes

- Releasing one of several tasks preserves the current branch and shared description.
- Releasing the last task clears the description and switches a present checkout back to its idle branch. Uncommitted or untracked changes block that final release.
- A missing checkout can still release tasks through the registry. An unknown or incorrectly assigned task raises `WorktreeError`.
- Run from a checkout of the configured Git repository. A missing registry raises `WorktreeError` and the CLI reports the expected config path.
