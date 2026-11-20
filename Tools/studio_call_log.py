"""Append completed public tool calls to a daily UTF-8 text log."""

from contextlib import contextmanager
from datetime import datetime
import json
import os
from pathlib import Path
import sys

_CONFIGURE_PATH = Path(__file__).resolve().parents[1] / "Configure.json"


def document_folder_from_argv(argv):
    """Recover an explicit destination when the normal argument parser fails."""
    folder = None
    for index, arg in enumerate(argv):
        if arg == "--":
            break
        if arg.startswith("--document-folder-path="):
            folder = arg.partition("=")[2]
        elif arg == "--document-folder-path" and index + 1 < len(argv):
            candidate = argv[index + 1]
            if not candidate.startswith("-"):
                folder = candidate
    return folder


def runtime_subpath():
    try:
        settings = json.loads(_CONFIGURE_PATH.read_text(encoding="utf-8-sig"))
        value = settings.get("SubRuntimeDataPath") if isinstance(settings, dict) else None
        if isinstance(value, str) and value.strip() and "\0" not in value:
            path = Path(value)
            if path.parts and not path.anchor and ".." not in path.parts:
                return path
        raise ValueError("SubRuntimeDataPath must be a relative directory under the document folder.")
    except (OSError, ValueError) as error:
        raise ValueError(f"Invalid Agent Studio configuration at {_CONFIGURE_PATH}. {error}") from error


def _line(timestamp, name, value):
    try:
        payload = json.dumps(value, default=str, ensure_ascii=True, separators=(",", ":"))
    except (TypeError, ValueError, RecursionError):
        # Malformed Python arguments still reach the public API's own validation.
        payload = json.dumps(repr(value), ensure_ascii=True)
    return f"{timestamp.isoformat(timespec='milliseconds')}: {name} {payload}\n"


def _append(path, pair):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+b") as stream:
        if os.name == "nt":
            import msvcrt
            stream.seek(0)
            msvcrt.locking(stream.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(stream.fileno(), fcntl.LOCK_EX)
        stream.seek(0, os.SEEK_END)
        stream.write(pair.encode("utf-8"))


@contextmanager
def log_call(document_folder_path, tool, name, inputs, *, strict=False):
    started = datetime.now().astimezone()
    try:
        folder = os.fspath(document_folder_path)
        if not isinstance(folder, str) or not folder.strip() or "\0" in folder:
            raise ValueError("Invalid document folder")
        directory = Path(folder).resolve() / runtime_subpath() / tool / "CallLog"
        if strict:
            directory.mkdir(parents=True, exist_ok=True)
    except (OSError, RuntimeError, TypeError, ValueError) as error:
        if strict:
            raise ValueError(f"Could not resolve the call log directory. {error}") from error
        # The tool reports its own argument and configuration errors.
        yield lambda value: None
        return

    first = _line(started, name, inputs)
    output = None

    def record(value):
        nonlocal output
        output = value

    try:
        yield record
    except BaseException as error:
        output = {"error": f"{type(error).__name__}: {error}"}
        raise
    finally:
        second = _line(datetime.now().astimezone(), name, output)
        path = directory / f"{started.date()}.txt"
        try:
            _append(path, first + second)
        except OSError as error:
            print(f"Could not append call log at {path}: {error}", file=sys.stderr)
