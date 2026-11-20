---
name: agent-studio-setup
toolName: setup
description: "Initialize the Studio worktree registry for a document folder."
---

# agent_studio_worktrees.setup

Initialize the Studio worktree registry for a document folder.

## Usage

With `AgentStudio/Tools/Worktree` on the Python import path and `docs` set to the document folder path:

```python
from agent_studio_worktrees import setup

result = setup(docs)
```

From PowerShell, with the variables in the [worktree usage guide](../agent-studio-worktrees.md#cli):

```powershell
& $studioPython $worktreeCli setup --document-folder-path $studioDocs
```

## Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `document_folder_path` | string or path-like object | Required | CLI `--document-folder-path`. Document folder in which to initialize the registry. |

## Output

Python returns a dictionary and the CLI prints the same data as a JSON object.

- `worktrees` — Array of stored worktree records, initially empty.
- `git-common-dir` — Absolute path to the shared Git directory. First recorded when a worktree is created.

## Notes

- Creates `<SubRuntimeDataPath>/Worktree/agent-studio-configure.json` under the document folder. `AgentStudio/Configure.json` sets `SubRuntimeDataPath` to `AgentStudioRuntimeData` by default.
- The first worktree command moves an existing `Studio/agent-studio-configure.json` into the configured location if the destination registry does not exist.
- Setup can run from any directory. Use the same document folder for subsequent calls in that repository.
