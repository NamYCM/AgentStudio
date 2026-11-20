---
name: agent-studio-get-worktree
toolName: get-worktree
description: "List managed worktrees and their task assignments, optionally filtering on both fields."
---

# agent_studio_worktrees.get_worktree

List managed worktrees and their task assignments, optionally filtering on both fields.

## Usage

With `AgentStudio/Tools/Worktree` on the Python import path and `docs` set to the document folder path:

```python
from agent_studio_worktrees import get_worktree

result = get_worktree(docs, worktree_name="slot", working_task_id="TASK-123")
```

From PowerShell, with the variables in the [worktree usage guide](../agent-studio-worktrees.md#cli):

```powershell
& $studioPython $worktreeCli get-worktree --document-folder-path $studioDocs --worktree-name slot --working-task-id TASK-123
```

## Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `document_folder_path` | string or path-like object | Required | CLI `--document-folder-path`. Document folder containing the registry created by `setup`. |
| `worktree_name` | string | `None` | CLI `--worktree-name`. Exact, case-sensitive worktree name. |
| `working_task_id` | string | `None` | CLI `--working-task-id`. Include only worktrees holding this exact task ID. |

## Output

Python returns a list and the CLI prints a JSON array. An empty result is `[]`. Each matching record contains the following fields.

- `worktree-name` — Registered checkout name.
- `worktree-path` — Absolute path to the checkout.
- `working-task-id` — Array of assigned task IDs. An empty array means the worktree is free.
- `short-description` (optional) — Shared description of the assigned work.
- `status` — `available` when the managed checkout is present, or `missing` when Studio cannot identify it at the registered path.

## Notes

- Omit both filters to list all managed worktrees. Supplying both requires both to match.
- A missing managed checkout still appears in the results. Other checkouts created outside Studio are excluded.
- Run from a checkout of the configured Git repository. A missing registry raises `WorktreeError` and the CLI reports the expected config path.
