"""Preview/apply relocation of exposed tool/guide pairs; no runtime dependencies."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
from Core.action_guides import guides_for_role

LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\n]+)\)")
ROOT = Path(__file__).resolve().parent.parent


def normalize(path):
    return PurePosixPath(path).as_posix()


def relative(root, path):
    return path.relative_to(root).as_posix()


def target(root, source, value):
    raw, sep, fragment = value.partition("#")
    if not raw or "://" in raw or raw.startswith(("<", "/")) or " " in raw:
        return None, fragment
    path = (root / source).parent / raw
    try:
        return relative(root, path.resolve()), fragment
    except ValueError:
        return None, fragment


def files(root):
    result = {}
    for p in root.rglob("*"):
        if p.is_file() and not any(x in {".git", "__pycache__", ".venv"} for x in p.relative_to(root).parts):
            if p.suffix in {".md", ".py", ".json", ".mjs"}:
                result[relative(root, p)] = p.read_text(encoding="utf-8")
    return result


def catalog(root):
    return json.loads((root / "Tools/Core/tool_catalog.json").read_text(encoding="utf-8"))


def anchor(s):
    return re.sub(r"[^\w\s-]", "", s.lower()).replace(" ", "-")


def section(text, fragment):
    if not fragment:
        return text
    lines = text.splitlines(keepends=True)
    headings = [(i, len(m[1]), anchor(m[2])) for i, line in enumerate(lines)
                if (m := re.match(r"^(#{1,6})\s+(.+?)\s*$", line))]
    for idx, (line, level, slug) in enumerate(headings):
        if slug == fragment:
            end = next((n for n, depth, _ in headings[idx+1:] if depth <= level), len(lines))
            return "".join(lines[line:end])
    return ""


def reachability(root, texts):
    roles = sorted(p for p in texts if re.fullmatch(r"Roles/[^/]+\.md", p))
    reached = {}
    for role in roles:
        name = Path(role).stem
        visited = set()
        def visit(path, fragment=""):
            key = (path, fragment)
            if key in visited or path not in texts:
                return
            visited.add(key)
            reached.setdefault(path, set()).add(name)
            # A tool guide is a leaf for role usage. Its operational dependencies
            # do not imply that the invoking role should read another role.
            if path.startswith("Tools/") and not path.startswith("Tools/ActionGuide/"):
                return
            body = section(texts[path], fragment)
            if path.endswith("/spawn_sub_agent.md") and name == "Orchestrator" and not fragment:
                body = section(texts[path], "standalone-helpers")
            for match in LINK.finditer(body):
                dest, frag = target(root, path, match[2])
                if dest and dest.endswith(".md"):
                    if dest.startswith("Roles/") and dest != role:
                        continue
                    visit(dest, frag)
        visit(role)
        # Runtime-selected guides are conditional role dependencies, not movable tool pairs.
        for guide in guides_for_role(name):
            visit(guide)
        # The generated recorded-worker spawn payload supplies this section
        # independently of role Markdown links. Count it for worker roles.
        if name != "Orchestrator":
            for p in texts:
                if p.startswith("Workflows/") and Path(p).name == "spawn_sub_agent.md":
                    visit(p, "worker-communication")
        # Applicable extension documents count with their parent role.
        extension = {"Engineering": "UnityEngineer.md", "QA": "UnityQA.md"}.get(name)
        if extension:
            for p in texts:
                if p.startswith("Extensions/") and Path(p).name == extension:
                    visit(p)
    return reached, {Path(p).stem for p in roles}


def preview(root, overrides=None):
    root = Path(root).resolve()
    texts = files(root)
    tools = catalog(root)
    reached, roles = reachability(root, texts)
    moves, usage = {}, {}
    overrides = overrides or {}
    unknown = set(overrides) - set(tools)
    if unknown:
        raise ValueError("Unknown tool IDs: " + ", ".join(sorted(unknown)))
    for key, entry in tools.items():
        guide, script = entry["guide"], entry["script"]
        if guide not in texts or script not in texts:
            raise ValueError("Missing pair: " + key)
        owners = set(overrides.get(key, reached.get(guide, set())))
        if not owners <= roles:
            raise ValueError("Unknown role in override for " + key)
        usage[key] = sorted(owners)
        if entry.get("pinned") or guide.startswith("Tools/ActionGuide/") or script.startswith("Tools/ActionGuide/"):
            continue
        workers = roles - {"Orchestrator"}
        if owners and owners == roles:
            folder = "Tools/AllRole/"
        elif owners and "Orchestrator" in roles and owners == workers:
            folder = "Tools/AllWorker/"
        else:
            folder = "Tools/" + (".".join(sorted(owners)) + "/" if owners else "")
        for old in (guide, script):
            new = folder + Path(old).name
            if old != new:
                if new in texts or new in moves.values():
                    raise ValueError("Destination collision: " + new)
                moves[old] = new
    return {"moves": moves, "usage": usage, "overrides": overrides,
            "note": "Review ambiguous links/delegation and supply explicit usage overrides before applying."}


def apply(root, plan):
    root = Path(root).resolve()
    current = preview(root, plan.get("overrides"))
    if current["moves"] != plan["moves"] or current["usage"] != plan["usage"]:
        raise ValueError("Stale preview; recompute before applying")
    moves = current["moves"]
    if not moves:
        return current
    texts = files(root)
    updates = {}
    for path, text in texts.items():
        dest = moves.get(path, path)
        def fix(match):
            old, fragment = target(root, path, match[2])
            if old is None or old not in texts:
                return match[0]
            new = moves.get(old, old)
            if dest == path and new == old:
                return match[0]
            href = os.path.relpath(root / new, (root / dest).parent).replace(os.sep, "/")
            return "[" + match[1] + "](" + href + ("#" + fragment if fragment else "") + ")"
        if path.endswith(".md"):
            text = LINK.sub(fix, text)
        for old, new in sorted(moves.items(), key=lambda pair: -len(pair[0])):
            text = text.replace(old, new)
        if path.endswith(".py") and path in moves and "from cli import main" in text:
            depth = len(PurePosixPath(dest).parts) - 2
            text = re.sub(r"parents\[\d+\] / \"Core\"", 'parents[' + str(depth) + '] / "Core"', text)
        if text != texts[path] or dest != path:
            updates[dest] = text
    # All destinations checked before mutation. No hidden commit or push.
    for dest, text in updates.items():
        p = root / dest
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    for old in moves:
        (root / old).unlink()
    for p in sorted((root / "Tools").rglob("*"), key=lambda p: -len(p.parts)):
        if p.is_dir() and not any(p.iterdir()):
            p.rmdir()
    return current


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--studio-root", type=Path, default=ROOT)
    parser.add_argument("--overrides", type=Path, help="JSON mapping tool IDs to exact role filename stems")
    parser.add_argument("--apply", type=Path, help="Apply a saved preview JSON")
    args = parser.parse_args()
    try:
        root = args.studio_root.resolve()
        overrides = json.loads(args.overrides.read_text(encoding="utf-8")) if args.overrides else {}
        result = apply(root, json.loads(args.apply.read_text(encoding="utf-8"))) if args.apply else preview(root, overrides)
        print(json.dumps(result, indent=2, ensure_ascii=True))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(json.dumps({"status": "error", "message": str(e)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
