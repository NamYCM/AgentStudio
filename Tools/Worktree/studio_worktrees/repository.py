"""Run Git against the invoking repository and its managed checkouts."""

from contextlib import contextmanager
from dataclasses import dataclass
import os
from pathlib import Path, PureWindowsPath
import subprocess

from . import WorktreeError
from .registry import path_key

_REPOSITORY_OVERRIDES = {
    "GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE", "GIT_PREFIX",
    "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE",
}
_MARKER = "agent-studio-worktree-id"


@dataclass(frozen=True)
class Checkout:
    path: Path
    bare: bool
    lock_reason: str | None


def git(location, *arguments, check=True):
    # Each call must use the supplied directory, even if a caller inherited Git hook variables.
    environment = {key: value for key, value in os.environ.items() if key not in _REPOSITORY_OVERRIDES}
    try:
        result = subprocess.run(
            ["git", *arguments], cwd=location, env=environment, stdin=subprocess.DEVNULL,
            capture_output=True, encoding="utf-8", errors="surrogateescape",
        )
    except FileNotFoundError as error:
        raise WorktreeError(f"Could not run Git from {location}. Ensure Git is on PATH.") from error
    if check and result.returncode:
        detail = "\n".join(part.strip() for part in (result.stdout, result.stderr) if part.strip())
        raise WorktreeError(f"Git {arguments[0]} failed. {detail}")
    return result


class Repository:
    def __init__(self, config):
        self.invoking_directory = Path.cwd()
        result = self.run("rev-parse", "--path-format=absolute", "--git-common-dir", check=False)
        if result.returncode:
            detail = result.stderr.strip()
            raise WorktreeError(f"Could not find Git repository from the current directory. {detail}")
        self.common_directory = Path(result.stdout.rstrip("\r\n")).resolve()
        bound = config.get("git-common-dir")
        if bound is not None and path_key(bound) != path_key(self.common_directory):
            raise WorktreeError(f"This Studio config belongs to a different Git repository at {bound}.")

    def run(self, *arguments, location=None, check=True):
        return git(self.invoking_directory if location is None else location, *arguments, check=check)

    def checkouts(self):
        output = self.run("worktree", "list", "--porcelain", "-z").stdout
        entries = []
        for record in output.split("\0\0"):
            if record:
                fields = record.split("\0")
                path = Path(fields[0].removeprefix("worktree "))
                lock_reason = next(
                    (field.removeprefix("locked ") for field in fields[1:] if field.startswith("locked ")),
                    None,
                )
                entries.append(Checkout(path, "bare" in fields[1:], lock_reason))
        return entries

    def local_branches(self):
        output = self.run("for-each-ref", "--format=%(refname:lstrip=2)", "refs/heads/").stdout
        return output.splitlines()

    def validate_branch_name(self, name):
        if not isinstance(name, str) or not name.strip() or "\0" in name or name.startswith("-"):
            raise WorktreeError(f"Invalid Git branch name {name!r}.")
        valid = self.run("check-ref-format", "--branch", name, check=False)
        if valid.returncode or valid.stdout.rstrip("\r\n") != name:
            raise WorktreeError(f"Invalid Git branch name {name!r}.")

    def validate_worktree_name(self, name):
        self.validate_branch_name(name)
        if (
            any(character in name for character in '/\\<>:"|?*')
            or name.endswith(".")
            or PureWindowsPath(name).is_reserved()
        ):
            raise WorktreeError(f"Worktree name {name!r} must be a valid folder name.")

    def resolve_start(self, start_branch):
        if start_branch.startswith("refs/heads/") or start_branch.startswith("refs/remotes/"):
            refs = (start_branch,)
        else:
            refs = (f"refs/heads/{start_branch}", f"refs/remotes/{start_branch}")
        if "\0" not in start_branch:
            for ref in refs:
                if self.run("check-ref-format", ref, check=False).returncode:
                    continue
                result = self.run("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}", check=False)
                if result.returncode == 0:
                    return result.stdout.strip(), ref
        raise WorktreeError(f"Start branch {start_branch!r} was not found among local or remote-tracking branches.")

    def _marker_path(self, path):
        result = self.run("rev-parse", "--absolute-git-dir", location=path, check=False)
        if result.returncode:
            return None
        git_directory = Path(result.stdout.rstrip("\r\n")).resolve()
        if git_directory.parent != self.common_directory / "worktrees":
            return None
        return git_directory / _MARKER

    def mark(self, path, identifier):
        marker = self._marker_path(path)
        if marker is None:
            raise WorktreeError(f"Could not identify the Git metadata for the new worktree at {path}.")
        marker.write_text(identifier, encoding="ascii")

    def discard_failed_creation(self, entry, lock_reason):
        path = entry["worktree-path"]
        for checkout in self.checkouts():
            if path_key(checkout.path) != path_key(path):
                continue
            if checkout.lock_reason == lock_reason:
                self.run("worktree", "unlock", path)
            elif not self.is_managed_checkout(entry, {path_key(path)}):
                return
            self.run("worktree", "remove", path)
            return

    def is_managed_checkout(self, entry, listed_paths):
        path = Path(entry["worktree-path"])
        if path_key(path) not in listed_paths or not path.is_dir():
            return False
        marker = self._marker_path(path)
        try:
            return marker is not None and marker.read_text(encoding="ascii") == entry["worktree-id"]
        except (FileNotFoundError, UnicodeError):
            return False

    def _require_marker_path(self, path):
        marker = self._marker_path(path)
        if marker is None:
            raise WorktreeError(f"Could not identify Git metadata for the worktree at {path}.")
        return marker

    def require_clean(self, path, *, allow_untracked=False):
        untracked = "--untracked-files=no" if allow_untracked else "--untracked-files=all"
        status = self.run(
            "status", "--porcelain=v1", untracked, "--ignore-submodules=none", location=path
        ).stdout
        if status:
            raise WorktreeError(f"Worktree at {path} has uncommitted or untracked changes.")
        git_directory = self._require_marker_path(path).parent
        operations = ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply")
        if any((git_directory / name).exists() for name in operations):
            raise WorktreeError(f"A Git operation is in progress in the worktree at {path}.")

    def switch(self, path, branch):
        self.run("switch", "--no-guess", "--no-overwrite-ignore", "--", branch, location=path)

    @contextmanager
    def new_branch(self, name, start_commit):
        self.run("branch", "--no-track", "--", name, start_commit)
        try:
            yield
        except (WorktreeError, OSError, KeyboardInterrupt) as error:
            ref = f"refs/heads/{name}"
            occupied = self.run("for-each-ref", "--format=%(worktreepath)", ref).stdout
            if occupied.strip():
                raise WorktreeError(f"{error}\nRetained branch {name!r} because it is checked out.") from error
            # The expected old value protects commits made after branch creation.
            result = self.run("update-ref", "-d", ref, start_commit, check=False)
            if result.returncode:
                raise WorktreeError(f"{error}\nCould not roll back branch {name!r}. {result.stderr.strip()}") from error
            raise

    def _head(self, path):
        branch = self.run("symbolic-ref", "--quiet", "HEAD", location=path, check=False)
        if branch.returncode == 0:
            return branch.stdout.strip().removeprefix("refs/heads/"), False
        return self.run("rev-parse", "--verify", "HEAD", location=path).stdout.strip(), True

    def _restore(self, path, head):
        name, detached = head
        if detached:
            self.run("switch", "--detach", "--no-overwrite-ignore", name, location=path)
        else:
            self.switch(path, name)

    @contextmanager
    def checkout_change(self, path, *, idle_branch=None):
        self.require_clean(path, allow_untracked=idle_branch is not None)
        recovery_head = (idle_branch, False) if idle_branch is not None else self._head(path)
        try:
            yield
        except (WorktreeError, OSError, KeyboardInterrupt) as error:
            try:
                git_directory = self._require_marker_path(path).parent
                if (git_directory / "MERGE_HEAD").is_file():
                    self.run("merge", "--abort", location=path)
                if self._head(path) != recovery_head:
                    try:
                        self._restore(path, recovery_head)
                    except WorktreeError:
                        # A post-checkout hook can fail after Git has switched branches.
                        if self._head(path) != recovery_head:
                            raise
            except (WorktreeError, OSError) as recovery:
                raise WorktreeError(f"{error}\nCould not restore the previous checkout. {recovery}") from error
            raise

    def reuse_task_branch(self, path, task_id, commit, start_name):
        self.switch(path, task_id)
        self.run(
            "merge", "--no-ff", "--no-squash", "--commit", "--no-edit",
            "--no-autostash", "--no-overwrite-ignore",
            "-m", f"Merge {start_name} into {task_id}", commit, location=path,
        )
