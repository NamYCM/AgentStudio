"""Private Git and registry support for agent_studio_worktrees."""

from pathlib import Path
import sys

# Direct script execution and Python callers put Worktree on the import path.
_tools = str(Path(__file__).resolve().parents[2])
if _tools not in sys.path:
    sys.path.append(_tools)


class WorktreeError(Exception):
    """The command could not complete."""
