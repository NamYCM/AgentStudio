"""Python API and JSON CLI for Studio's managed Git worktrees."""

import argparse
from contextlib import nullcontext
from functools import wraps
from inspect import signature
import json
import os
from pathlib import Path
import sys
from uuid import uuid4

from studio_worktrees import WorktreeError
from studio_worktrees.registry import open_registry, path_key, stage_registry
from studio_worktrees.repository import Repository
from studio_call_log import document_folder_from_argv, log_call

__all__ = [
    "WorktreeError", "setup", "create_worktree", "use_worktree", "free_worktree",
    "get_worktree", "delete_worktree",
]

DELETE_PROMPT = "Are you sure? Usually agent should not delete a worktree exception for human request"
START_BRANCH_HELP = "It mostly the current branch of the caller"


def _logged(operation):
    parameters = signature(operation)

    @wraps(operation)
    def logged(*args, **kwargs):
        log_kwargs = kwargs.copy()
        if "confirm" in log_kwargs:
            log_kwargs["confirm"] = log_kwargs["confirm"] is not None
        try:
            bound = parameters.bind(*args, **log_kwargs)
            bound.apply_defaults()
            inputs = bound.arguments
        except TypeError:
            # The operation raises its native Python argument error inside the log scope.
            inputs = {"positional": args, "keywords": log_kwargs}
        folder = args[0] if args else kwargs.get("document_folder_path")
        with log_call(folder, "Worktree", operation.__name__, inputs) as record:
            result = operation(*args, **kwargs)
            record(result)
            return result

    return logged


def _required_text(value, label):
    if not isinstance(value, str) or not value.strip() or "\0" in value:
        raise WorktreeError(f"A non-empty {label} is required.")


def _record(config, name):
    _required_text(name, "worktree name")
    for entry in config["worktrees"]:
        if os.path.normcase(entry["worktree-name"]) == os.path.normcase(name):
            return entry
    raise WorktreeError(f"No managed worktree named {name!r}.")


def _owner(config, task_id):
    for entry in config["worktrees"]:
        if task_id in entry["working-task-id"]:
            return entry
    return None


def _listed_paths(checkouts):
    return {path_key(checkout.path) for checkout in checkouts}


def _public(entry, available):
    result = {key: value for key, value in entry.items() if key != "worktree-id"}
    result["status"] = "available" if available else "missing"
    return result


def _save(path, config):
    with stage_registry(path, config) as commit:
        commit()


@_logged
def setup(document_folder_path):
    """Initialize this document folder's registry, preserving any existing config."""
    with open_registry(document_folder_path, setup=True) as (path, config):
        if config is None:
            config = {"worktrees": []}
            _save(path, config)
        return config


def _choose_name(repo, config, checkouts, parent, requested):
    occupied = {path_key(checkout.path.name) for checkout in checkouts}
    occupied.update(path_key(entry["worktree-name"]) for entry in config["worktrees"])
    occupied.update(path_key(branch.split("/", 1)[0]) for branch in repo.local_branches())

    def taken(name):
        return path_key(name) in occupied or os.path.lexists(parent / name)

    if requested is not None:
        repo.validate_worktree_name(requested)
        if taken(requested):
            raise WorktreeError(f"Worktree name {requested!r} is already used by a worktree, branch, or folder.")
        return requested

    index = 1
    while taken(f"worktree-{index}"):
        index += 1
    return f"worktree-{index}"


@_logged
def create_worktree(document_folder_path, worktree_name=None):
    """Create a managed linked checkout and its idle branch from the current HEAD."""
    with open_registry(document_folder_path) as (path, config):
        repo = Repository(config)
        checkouts = repo.checkouts()
        main = checkouts[0]
        if main.bare:
            raise WorktreeError("Creating a Studio worktree requires a repository with a main checkout.")
        parent = main.path.resolve().parent
        name = _choose_name(repo, config, checkouts, parent, worktree_name)
        destination = parent / name
        head = repo.run("rev-parse", "--verify", "HEAD^{commit}").stdout.strip()
        entry = {
            "worktree-name": name,
            "worktree-path": str(destination),
            "worktree-id": uuid4().hex,
            "working-task-id": [],
        }
        config["git-common-dir"] = str(repo.common_directory)
        config["worktrees"].append(entry)
        lock_reason = f"Studio worktree creation {entry['worktree-id']}"
        with stage_registry(path, config) as commit, repo.new_branch(name, head):
            try:
                repo.run("worktree", "add", "--lock", "--reason", lock_reason, str(destination), name)
                repo.mark(destination, entry["worktree-id"])
                repo.run("worktree", "unlock", str(destination))
                commit()
            except (OSError, WorktreeError, KeyboardInterrupt) as error:
                try:
                    repo.discard_failed_creation(entry, lock_reason)
                except (OSError, WorktreeError) as recovery:
                    raise WorktreeError(f"{error}\nCould not remove the unregistered worktree. {recovery}") from error
                raise
        return _public(entry, True)


def _activation_start(repo, config, entry, task_id, start_branch):
    if start_branch is None or (isinstance(start_branch, str) and not start_branch.strip()):
        raise WorktreeError(
            f"--start-branch is required when assigning the first task to free worktree "
            f"{entry['worktree-name']!r}. {START_BRANCH_HELP}."
        )
    _required_text(start_branch, "start branch")
    if any(os.path.normcase(other["worktree-name"]) == os.path.normcase(task_id) for other in config["worktrees"]):
        raise WorktreeError(f"Task branch {task_id!r} is reserved as a managed worktree's idle branch.")
    return repo.resolve_start(start_branch)


@_logged
def use_worktree(document_folder_path, worktree_name, task_id, short_description=None, *, start_branch=None):
    """Assign a task and optionally update the shared worktree description."""
    with open_registry(document_folder_path) as (path, config):
        repo = Repository(config)
        entry = _record(config, worktree_name)
        _required_text(task_id, "task ID")
        if short_description is not None and not isinstance(short_description, str):
            raise WorktreeError("The short description must be text.")
        owner = _owner(config, task_id)
        if owner is not None and owner is not entry:
            raise WorktreeError(f"Task ID {task_id!r} is already assigned to worktree {owner['worktree-name']!r}.")
        if not repo.is_managed_checkout(entry, _listed_paths(repo.checkouts())):
            raise WorktreeError(f"Managed worktree {worktree_name!r} is missing.")

        was_free = not entry["working-task-id"]
        if was_free:
            repo.validate_branch_name(task_id)
            start_commit, start_ref = _activation_start(repo, config, entry, task_id, start_branch)
        if owner is None:
            entry["working-task-id"].append(task_id)
        if short_description is not None:
            entry["short-description"] = short_description

        checkout = Path(entry["worktree-path"])
        with stage_registry(path, config) as commit:
            if was_free:
                existing = task_id in repo.local_branches()
                branch = nullcontext() if existing else repo.new_branch(task_id, start_commit)
                with branch, repo.checkout_change(checkout, idle_branch=entry["worktree-name"]):
                    if existing:
                        repo.reuse_task_branch(checkout, task_id, start_commit, start_ref)
                    else:
                        repo.switch(checkout, task_id)
                    commit()
            else:
                commit()
        return _public(entry, True)


@_logged
def free_worktree(document_folder_path, worktree_name, task_id):
    """Release one task, returning the checkout to its idle branch after the last task."""
    with open_registry(document_folder_path) as (path, config):
        repo = Repository(config)
        entry = _record(config, worktree_name)
        _required_text(task_id, "task ID")
        owner = _owner(config, task_id)
        if owner is None:
            raise WorktreeError(f"Task ID {task_id!r} is not assigned to worktree {worktree_name!r}.")
        if owner is not entry:
            raise WorktreeError(f"Task ID {task_id!r} is assigned to worktree {owner['worktree-name']!r}.")
        available = repo.is_managed_checkout(entry, _listed_paths(repo.checkouts()))
        tasks = entry["working-task-id"]
        tasks.remove(task_id)
        if not tasks:
            entry.pop("short-description", None)

        return_to_idle = available and not tasks
        checkout = Path(entry["worktree-path"])
        branch_change = repo.checkout_change(checkout) if return_to_idle else nullcontext()
        with stage_registry(path, config) as commit, branch_change:
            if return_to_idle:
                repo.switch(checkout, entry["worktree-name"])
            commit()
        return _public(entry, available)


@_logged
def get_worktree(document_folder_path, worktree_name=None, working_task_id=None):
    """Return managed worktrees matching both supplied filters."""
    with open_registry(document_folder_path) as (_, config):
        if worktree_name is not None:
            _required_text(worktree_name, "worktree name")
        if working_task_id is not None:
            _required_text(working_task_id, "task ID")
        repo = Repository(config)
        listed_paths = _listed_paths(repo.checkouts())
        return [
            _public(entry, repo.is_managed_checkout(entry, listed_paths))
            for entry in config["worktrees"]
            if (worktree_name is None or worktree_name == entry["worktree-name"])
            and (working_task_id is None or working_task_id in entry["working-task-id"])
        ]


def _deletable(config, name):
    entry = _record(config, name)
    if entry["working-task-id"]:
        raise WorktreeError(f"Worktree {name!r} has assigned tasks. Free them before deleting it.")
    return entry


def _check_delete_location(repo, entry, config_path):
    checkout = Path(entry["worktree-path"]).resolve()
    if repo.invoking_directory.resolve().is_relative_to(checkout):
        raise WorktreeError("Run DeleteWorktree from another checkout to remove this worktree.")
    if config_path.resolve().is_relative_to(checkout):
        raise WorktreeError("This worktree contains the Studio registry. Move the document folder before deleting it.")


@_logged
def delete_worktree(document_folder_path, worktree_name, *, confirm=None):
    """Delete an empty managed worktree after a callback obtains a human's explicit yes."""
    with open_registry(document_folder_path) as (registry_path, config):
        document_folder_path = Path(document_folder_path).resolve()
        repo = Repository(config)
        entry = _deletable(config, worktree_name)
        identifier = entry["worktree-id"]
        was_available = repo.is_managed_checkout(entry, _listed_paths(repo.checkouts()))
        if was_available:
            _check_delete_location(repo, entry, registry_path)

    reply = confirm(DELETE_PROMPT) if confirm is not None else None
    if not isinstance(reply, str) or reply.strip().lower() != "yes":
        raise WorktreeError("Deletion cancelled. An explicit yes is required.")

    with open_registry(document_folder_path) as (path, config):
        if path != registry_path:
            raise WorktreeError("The Studio registry location changed while awaiting confirmation. Retry deletion.")
        repo = Repository(config)
        entry = _deletable(config, worktree_name)
        if entry["worktree-id"] != identifier:
            raise WorktreeError(f"Worktree {worktree_name!r} changed while awaiting confirmation. Retry deletion.")
        config["worktrees"].remove(entry)
        with stage_registry(path, config) as commit:
            available = repo.is_managed_checkout(entry, _listed_paths(repo.checkouts()))
            if available:
                if not was_available:
                    raise WorktreeError(f"Worktree {worktree_name!r} became available while awaiting confirmation. Retry deletion.")
                _check_delete_location(repo, entry, path)
                repo.run("worktree", "remove", entry["worktree-path"])
            commit()
        return {"worktree-name": entry["worktree-name"], "deleted": True}


def _confirm_in_terminal(prompt):
    if not sys.stdin.isatty():
        return ""
    print(f"{prompt} [type yes] ", end="", file=sys.stderr, flush=True)
    return sys.stdin.readline()


def _parser(argv):
    operations = {}

    class CommandParser(argparse.ArgumentParser):
        def error(self, message):
            operation = operations.get(argv[0]) if argv else None
            if operation is not None:
                folder = document_folder_from_argv(argv)
                with log_call(folder, "Worktree", operation.__name__, {"argv": argv}) as record:
                    record({"error": message})
            super().error(message)

    parser = CommandParser(description="Manage Agent Studio Git worktrees.")
    commands = parser.add_subparsers(required=True)

    def command(name, api, description):
        operations[name] = api
        subcommand = commands.add_parser(name, help=description, description=description)
        subcommand.add_argument("--document-folder-path", required=True, help="Resolved Studio document folder.")
        subcommand.set_defaults(api=api)
        return subcommand

    command("setup", setup, "Initialize the document folder's worktree registry.")
    create = command("create-worktree", create_worktree, "Create a managed Git worktree.")
    create.add_argument("worktree_name", nargs="?")
    use = command("use-worktree", use_worktree, "Assign a task to a managed worktree.")
    use.add_argument("worktree_name")
    use.add_argument("task_id")
    use.add_argument("--short-description")
    use.add_argument("--start-branch", help=START_BRANCH_HELP)
    free = command("free-worktree", free_worktree, "Release one task from a managed worktree.")
    free.add_argument("worktree_name")
    free.add_argument("task_id")
    get = command("get-worktree", get_worktree, "List managed worktrees.")
    get.add_argument("--worktree-name")
    get.add_argument("--working-task-id")
    delete = command("delete-worktree", delete_worktree, "Delete an empty worktree after confirmation.")
    delete.add_argument("worktree_name")
    delete.set_defaults(confirm=_confirm_in_terminal)
    return parser


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    arguments = vars(_parser(argv).parse_args(argv))
    api = arguments.pop("api")
    try:
        result = api(**arguments)
    except WorktreeError as error:
        message = str(error)
        encoding = sys.stderr.encoding or "utf-8"
        print(message.encode(encoding, "backslashreplace").decode(encoding), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("Cancelled.", file=sys.stderr)
        return 130
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
