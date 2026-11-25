"""Snapshot the supplied document repository against the current project's HEAD."""
import argparse
from pathlib import Path
import subprocess
import sys


def git(directory, *args):
    return subprocess.run(
        ["git", "-C", str(directory), *args], check=True,
        stdout=subprocess.PIPE, encoding="utf-8",
    ).stdout.strip()


def snapshot(documents):
    project = Path(git(Path.cwd(), "rev-parse", "--show-toplevel")).resolve()
    revision, subject = git(project, "log", "-1", "--encoding=UTF-8", "--format=%h%x00%s", "HEAD").split("\0", 1)
    documents = documents.resolve()
    if documents == project or Path(git(documents, "rev-parse", "--show-toplevel")).resolve() != documents:
        raise ValueError("Supply the root of a separate document repository.")
    git(documents, "add", "-A")
    changed = subprocess.run(["git", "-C", str(documents), "diff", "--cached", "--quiet"])
    if changed.returncode == 0:
        print("Document tree is clean.")
        return
    if changed.returncode != 1:
        changed.check_returncode()
    print(git(documents, "commit", "-m", f'Snapshot for commit {revision}: "{subject}"'))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document_path", type=Path)
    try:
        snapshot(parser.parse_args().document_path)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
