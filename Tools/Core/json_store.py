"""Human-readable JSON storage; no external dependencies."""
from contextlib import contextmanager
from datetime import datetime, timezone
import errno
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import tempfile
import time
import uuid


_WINDOWS = os.name == "nt"


def now():
    return datetime.now(timezone.utc).isoformat()


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", value):
        raise ValueError("Expected a stable identifier: " + repr(value))
    return value


def new_id(prefix):
    return prefix + "-" + uuid.uuid4().hex[:12]


def read(path, default=None):
    path = Path(path)
    if not path.exists() and default is not None:
        return default
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def atomic_write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix="." + path.name + ".", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


class Store:
    def __init__(self, document_root):
        self.root = Path(document_root).expanduser().resolve() / "Studio"
        self.requests = self.root / "Requests"
        self.locks = self.root / "Locks"

    def request_dir(self, request_id):
        return self.requests / identifier(request_id)

    def request(self, request_id):
        return self.request_dir(request_id) / "Request.json"

    def intake(self, request_id):
        return self.request_dir(request_id) / "Intake.json"

    def ticket(self, request_id, ticket_id):
        return self.request_dir(request_id) / "Tickets" / identifier(ticket_id) / "Ticket.json"

    def assignment(self, request_id, ticket_id, assignment_id):
        directory = self.request_dir(request_id) if ticket_id is None else self.ticket(request_id, ticket_id).parent
        return directory / "Assignments" / (identifier(assignment_id) + ".json")

    def message(self, request_id, message_id):
        return self.request_dir(request_id) / "Messages" / (identifier(message_id) + ".json")

    def tickets(self, request_id):
        return sorted(self.request_dir(request_id).glob("Tickets/*/Ticket.json"))

    def assignments(self, request_id):
        directory = self.request_dir(request_id)
        return sorted(directory.glob("Assignments/*.json")) + sorted(directory.glob("Tickets/*/Assignments/*.json"))

    def all_assignments(self):
        for request in sorted(self.requests.glob("*/Request.json")):
            yield from self.assignments(request.parent.name)

    def find_assignment(self, request_id, assignment_id):
        identifier(assignment_id)
        paths = [p for p in self.assignments(request_id) if p.stem == assignment_id]
        if len(paths) != 1:
            raise ValueError("Assignment not found or ambiguous: " + assignment_id)
        return paths[0]

    @contextmanager
    def lock(self, path, operation, owner="local-tool", timeout=15):
        path = Path(path).resolve()
        relative = path.relative_to(self.root.resolve()).as_posix()
        key = hashlib.sha256(os.path.normcase(str(path)).encode()).hexdigest()
        self.locks.mkdir(parents=True, exist_ok=True)
        lock = self.locks / (key + ".json")
        deadline = time.monotonic() + timeout
        while True:
            try:
                fd = os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
                break
            except FileExistsError:
                if time.monotonic() >= deadline:
                    raise TimeoutError("Locked: " + relative + "; inspect " + str(lock))
                time.sleep(0.1)
            except PermissionError as exc:
                # Windows may report EACCES while a competing lock file is
                # being deleted. Do not depend on exists(): delete-pending
                # files may already be invisible to that check. Only a
                # successful exclusive open grants ownership.
                if not _WINDOWS or exc.errno != errno.EACCES:
                    raise
                if time.monotonic() >= deadline:
                    raise
                time.sleep(0.1)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump({"file": relative, "owner": owner, "processId": os.getpid(),
                           "host": socket.gethostname(), "operation": operation,
                           "lockedAtUtc": now()}, stream, indent=2)
                stream.write("\n")
            yield
        finally:
            lock.unlink()

    @contextmanager
    def operation(self, request_id, operation, owner="local-tool", global_lock=False):
        # Global lock always precedes request lock. Writers serialize per request;
        # each written record additionally has its own visible lock.
        if global_lock:
            with self.lock(self.root / "Dispatch", operation, owner):
                with self.lock(self.request_dir(request_id), operation, owner):
                    yield
        else:
            with self.lock(self.request_dir(request_id), operation, owner):
                yield

    def write(self, path, value, operation, owner="local-tool"):
        with self.lock(path, operation, owner):
            atomic_write(path, value)
