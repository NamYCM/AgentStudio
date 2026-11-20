---
name: agent-studio-delete-worktree
toolName: delete-worktree
description: "Remove a managed worktree or clear its stale registry entry after human confirmation."
---

# agent_studio_worktrees.delete_worktree

Remove a managed worktree or clear its stale registry entry after human confirmation.

## Usage

With `AgentStudio/Tools/Worktree` on the Python import path and `docs` set to the document folder path:

```python
from agent_studio_worktrees import delete_worktree

result = delete_worktree(docs, "slot", confirm=lambda prompt: input(f"{prompt} [type yes] "))
```

From PowerShell, with the variables in the [worktree usage guide](../agent-studio-worktrees.md#cli):

```powershell
& $studioPython $worktreeCli delete-worktree --document-folder-path $studioDocs slot
```

## Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `document_folder_path` | string or path-like object | Required | CLI `--document-folder-path`. Document folder containing the registry created by `setup`. |
| `worktree_name` | string | Required | Positional CLI argument. Name of the managed worktree to remove. |
| `confirm` | callable `(str) -> str` | `None` | Python-only, keyword-only callback. Display the supplied prompt to a human and return their typed response. The CLI prompts in a terminal. |

## Output

Python returns a dictionary and the CLI prints the same data as a JSON object.

- `worktree-name` — Name removed from the registry.
- `deleted` — `true` on success, including when clearing a missing checkout’s entry.

## Notes

- Confirmation prompt: `Are you sure? Usually agent should not delete a worktree exception for human request`. Only `yes` is accepted after trimming whitespace and ignoring case. Missing or declined confirmation raises `WorktreeError`.
- Release all tasks first. Run deletion from another checkout. Git’s ordinary removal checks apply, including checks for local changes and locked worktrees.
- Deletion retains the branches. Studio checks the checkout’s identity again after confirmation.
- Run from a checkout of the configured Git repository. A missing registry raises `WorktreeError` and the CLI reports the expected config path.
