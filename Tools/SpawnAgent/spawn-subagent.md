---
name: agent-studio-spawn-subagent
toolName: spawn_subagent
description: "Launch a Codex, Claude Code, or Freebuff worker with a self-contained assignment, preview its command, or check the provider CLI."
---

# spawn_subagent

Run one assignment in a fresh provider session. The launcher waits for the worker and returns its exit code. Include the context the worker needs in the assignment.

## Usage

From the project root in PowerShell, preview a Codex assignment before launching it:

```powershell
$agentPython = "$env:USERPROFILE/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
$agentScript = (Resolve-Path 'AgentStudio/Tools/SpawnAgent/spawn_subagent.py').Path
$studioDocs = (Resolve-Path 'AgentWorkspace').Path
& $agentPython $agentScript --document-folder-path $studioDocs --provider codex --dry-run 'Review the changes in this repository.'
```

To run the assignment, omit `--dry-run`. To read it from a file or check the Freebuff installation:

```powershell
& $agentPython $agentScript --document-folder-path $studioDocs --provider claude --prompt-file '.\assignment.txt'
& $agentPython $agentScript --document-folder-path $studioDocs --provider freebuff --check
```

With `AgentStudio/Tools/SpawnAgent` on the Python import path, pass the same arguments to `main(argv)`:

```python
from spawn_subagent import main

exit_code = main([
    "--document-folder-path", "AgentWorkspace",
    "--provider", "codex", "--dry-run", "Review the changes in this repository.",
])
```

## Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `prompt` | string | Omitted | Positional assignment. Supply exactly one of `prompt` and `--prompt-file` for a run or preview. |
| `--prompt-file` | file path | Omitted | Read a nonempty UTF-8 assignment, optionally with a BOM. Relative paths resolve from the caller’s directory. |
| `--document-folder-path` | folder path | Required | Project document folder that anchors the call logs. |
| `--provider` | choice | `codex` | Select `codex`, `claude`, or `freebuff`. |
| `--mode` | choice | `auto` | Auto selects `headless` for Codex and Claude or `interactive` for Freebuff. An explicit mode must match the provider. |
| `--cwd` | folder path | Project root | Existing working directory for the worker. Defaults to the project containing the launcher, even when called from elsewhere. |
| `--model` | string | Provider’s current default | Provider model ID. Freebuff accepts a canonical ID or catalog row key and saves the preference on launch. |
| `--sandbox` | choice | `read-only` for Codex | Codex only. Choose `read-only` or `workspace-write`. |
| `--permission-mode` | choice | Claude’s configured permissions | Claude only. Choose `default`, `acceptEdits`, `plan`, or `dontAsk`. |
| `--timeout` | positive number | 180 seconds headless, unlimited interactive | Maximum worker runtime in seconds. |
| `--executable` | executable path | Automatic discovery | Use a specific provider CLI. On Windows, select the native executable. |
| `--dry-run` | flag | Off | Print the resolved launch details as JSON. Requires an assignment and a discoverable executable. |
| `--check` | flag | Off | Print the executable location and run its version check. Takes precedence over `--dry-run` and requires no assignment. |
| `-h`, `--help` | flag | Off | Display command usage. |

## Output

- **Headless run** — Codex or Claude emits its native JSON event stream on stdout. The launcher writes status to stderr and returns the worker’s exit code.
- **Interactive run** — Freebuff displays its terminal UI. The launcher returns the session’s exit code when available.
- **Dry run** — One JSON object contains `provider`, resolved `mode`, the `command` argument list, absolute `cwd`, and `requested_model`. The full assignment appears in `stdin` for headless mode or `interactive_prompt` for interactive mode. The other field is null.
- **Check** — Prints the provider and executable path followed by the provider’s version output. The version check has a 20-second timeout.
- **Exit codes** — The launcher uses `1` for launch or check failures, `2` for argument errors, `124` for a worker timeout, and `130` for cancellation. In Python, `main(argv)` returns an integer for completed runs. Argument errors and help raise argparse’s `SystemExit`.

## Notes

- Authenticate with the chosen provider before launching a worker. The provider can load its own project instructions and settings.
- Freebuff interactive mode uses a Windows terminal. Wait for the empty chat input, verify the model, and press **F2** to submit the assignment once. **Ctrl+C** ends the session.
- Freebuff model selections persist across runs. `--dry-run` and `--check` leave the saved model preference untouched.
- Calls, including `--dry-run` and `--check`, log their arguments and exit code or error under `<SubRuntimeDataPath>/SpawnAgent/CallLog/YYYY-MM-DD.txt` in the document folder. Logs contain inline prompts and the path supplied through `--prompt-file`. Assignment file contents and provider transcripts are excluded.
