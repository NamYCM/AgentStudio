"""Persist one Studio registry with a lock shared by concurrent commands."""

from contextlib import contextmanager
import json
import os
from pathlib import Path
import tempfile

from . import WorktreeError
from studio_call_log import runtime_subpath

_REGISTRY_NAME = "agent-studio-configure.json"

if os.name == "nt":
    import msvcrt
else:
    import fcntl


def path_key(path):
    return os.path.normcase(os.path.normpath(path))


@contextmanager
def _locked(path):
    # Keep the lock inode stable across commands and across registry replacements.
    with path.with_suffix(".lock").open("a+b") as lock:
        if os.name == "nt":
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        yield


def _read(path):
    try:
        config = json.loads(path.read_text(encoding="utf-8"))
        _validate(config)
    except (ValueError, KeyError, TypeError) as error:
        raise WorktreeError(f"Wrong format for Studio worktree config at {path}. {error}") from error
    return config


def _text(value):
    return isinstance(value, str) and bool(value.strip()) and "\0" not in value


def _validate(config):
    if not isinstance(config, dict) or not isinstance(config.get("worktrees"), list):
        raise ValueError("Expected a worktrees array.")
    if "git-common-dir" in config:
        common_dir = config["git-common-dir"]
        if not _text(common_dir) or not Path(common_dir).is_absolute():
            raise ValueError("Invalid Git repository identity.")
    elif config["worktrees"]:
        raise ValueError("Managed worktrees require a Git repository identity.")

    names = set()
    paths = set()
    tasks = set()
    for record in config["worktrees"]:
        if not isinstance(record, dict):
            raise ValueError("Expected a worktree record.")
        name = record["worktree-name"]
        path = record["worktree-path"]
        identifier = record["worktree-id"]
        assigned = record["working-task-id"]
        if not all(map(_text, (name, path, identifier))) or not Path(path).is_absolute():
            raise ValueError("Invalid worktree name, path, or identity.")
        if path_key(Path(path).name) != path_key(name):
            raise ValueError(f"Worktree name {name!r} does not match its folder.")
        if path_key(name) in names or path_key(path) in paths:
            raise ValueError(f"Duplicate worktree {name!r}.")
        if not isinstance(assigned, list) or not all(map(_text, assigned)):
            raise ValueError(f"Invalid task list for {name!r}.")
        if "short-description" in record and not isinstance(record["short-description"], str):
            raise ValueError(f"Invalid description for {name!r}.")
        names.add(path_key(name))
        paths.add(path_key(path))
        for task_id in assigned:
            if task_id in tasks:
                raise ValueError(f"Task ID {task_id!r} appears more than once.")
            tasks.add(task_id)


@contextmanager
def open_registry(document_folder_path, *, setup=False):
    try:
        folder = os.fspath(document_folder_path)
        if not _text(folder):
            raise ValueError("Expected a non-empty document folder path.")
        documents = Path(folder).resolve()
    except (TypeError, ValueError, OSError, RuntimeError) as error:
        raise WorktreeError(f"Invalid document folder path. {error}") from error
    try:
        path = documents / runtime_subpath() / "Worktree" / _REGISTRY_NAME
    except ValueError as error:
        raise WorktreeError(str(error)) from error
    legacy = documents / "Studio" / _REGISTRY_NAME
    missing = f"Missing setup step or wrong resolved document folder path. Expected {path}."
    try:
        if not setup and not legacy.is_file() and not path.is_file():
            raise WorktreeError(missing)
        path.parent.mkdir(parents=True, exist_ok=True)

        with _locked(path):
            if path.is_file():
                yield path, _read(path)
            elif legacy.is_file():
                with _locked(legacy):
                    config = _read(legacy)
                    legacy.rename(path)
                yield path, config
            elif setup:
                yield path, None
            else:
                raise WorktreeError(missing)
    except OSError as error:
        raise WorktreeError(f"Could not access Studio worktree config at {path}. {error}") from error


@contextmanager
def stage_registry(path, config):
    """Prepare the full replacement before changing Git, then yield its commit operation."""
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, prefix=".studio-worktrees-", delete=False
    ) as output:
        staged = Path(output.name)
        try:
            json.dump(config, output, indent=2, ensure_ascii=False)
            output.write("\n")
            output.flush()
            os.fsync(output.fileno())
            output.close()
            yield lambda: staged.replace(path)
        finally:
            output.close()
            staged.unlink(missing_ok=True)
