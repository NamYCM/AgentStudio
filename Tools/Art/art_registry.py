#!/usr/bin/env python3
"""Metadata-only ArtDoc registry CLI. Python 3.10+, standard library only."""

import argparse
import json
import os
from pathlib import Path
import re
import sys
import tempfile


class RegistryError(ValueError):
    pass


REQUIRED = {"brief", "function", "source_path", "reference_paths",
            "reference_notes", "pending_source_change"}
OPTIONAL = {"tags"}
RESERVED = re.compile(r"^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\.|$)", re.I)


def segment(value, label):
    if (not isinstance(value, str) or not value or value in {".", ".."}
            or value[-1:] in {".", " "}
            or any(ord(c) < 32 or c in '<>:"/\\|?*' for c in value)
            or RESERVED.match(value)):
        raise RegistryError(f"Unsafe {label}: {value!r}")
    return value


def relative_path(value, label):
    if not isinstance(value, str) or not value:
        raise RegistryError(f"{label} must be a nonempty relative path")
    for part in value.split("/"):
        segment(part, label)
    return value


def string(value, label, allow_empty=False):
    if not isinstance(value, str) or (not allow_empty and not value.strip()):
        raise RegistryError(f"{label} must be a {'possibly empty' if allow_empty else 'nonempty'} string")


def string_list(value, label, paths=False):
    if not isinstance(value, list):
        raise RegistryError(f"{label} must be an array")
    seen = set()
    for item in value:
        if paths:
            relative_path(item, label)
        else:
            string(item, label)
        key = item.casefold()
        if key in seen:
            raise RegistryError(f"Duplicate {label}: {item!r}")
        seen.add(key)


def check_asset(asset):
    if not isinstance(asset, dict) or not REQUIRED <= asset.keys() or asset.keys() - REQUIRED - OPTIONAL:
        raise RegistryError("Asset fields must be brief, function, source_path, reference_paths, "
                            "reference_notes, pending_source_change and optional tags (no id)")
    string(asset["brief"], "brief")
    string(asset["function"], "function")
    relative_path(asset["source_path"], "source_path")
    string_list(asset["reference_paths"], "reference_paths", paths=True)
    if not asset["reference_paths"]:
        raise RegistryError("reference_paths must contain at least one approved reference")
    if any(not path.startswith("References/") for path in asset["reference_paths"]):
        raise RegistryError("reference_paths must be under References/")
    string(asset["reference_notes"], "reference_notes", allow_empty=True)
    if type(asset["pending_source_change"]) is not bool:
        raise RegistryError("pending_source_change must be a boolean")
    if "tags" in asset:
        string_list(asset["tags"], "tags")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise RegistryError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def load_registries(art_doc):
    directory = art_doc / "Registry"
    registries = {}
    identities = {}
    if directory.is_symlink() or not directory.resolve().is_relative_to(art_doc):
        raise RegistryError("Registry directory must not be a symbolic link or escape ArtDoc")
    if not directory.exists():
        return registries, identities
    if not directory.is_dir():
        raise RegistryError("Registry must be a directory")
    categories = set()
    for path in sorted(directory.iterdir()):
        if path.suffix.casefold() != ".json":
            continue
        category = segment(path.stem, "category")
        if category.casefold() in categories:
            raise RegistryError(f"Case-only category alias: {category}")
        categories.add(category.casefold())
        if path.is_symlink() or not path.resolve().is_relative_to(directory.resolve()) or not path.is_file():
            raise RegistryError(f"Registry must be a regular JSON file: {path}")
        try:
            data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object,
                              parse_constant=lambda value: (_ for _ in ()).throw(
                                  RegistryError(f"Invalid JSON constant: {value}")))
        except (ValueError, OSError) as exc:
            raise RegistryError(f"Cannot read {path.name}: {exc}") from exc
        if (not isinstance(data, dict) or set(data) != {"schema_version", "assets"}
                or type(data["schema_version"]) is not int or data["schema_version"] != 1
                or not isinstance(data["assets"], list)):
            raise RegistryError(f"Invalid schema in {path.name}; expected schema_version 1 and assets array")
        for asset in data["assets"]:
            check_asset(asset)
            key = asset["source_path"].casefold()
            if key in identities:
                raise RegistryError(f"Duplicate source_path across registries: {asset['source_path']}")
            identities[key] = (category, asset)
        registries[category] = (path, data)
    return registries, identities


def category_name(requested, registries):
    segment(requested, "category")
    return next((name for name in registries if name.casefold() == requested.casefold()), requested)


def atomic_write(path, data):
    """Single writer precondition; replace only after complete JSON is durable."""
    encoded = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                         dir=path.parent, prefix=".art-registry-", suffix=".tmp",
                                         delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(encoded)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def boolean(value):
    if value.casefold() not in {"true", "false"}:
        raise argparse.ArgumentTypeError("expected true or false")
    return value.casefold() == "true"


def parser():
    root = argparse.ArgumentParser(description=__doc__)
    root.add_argument("--art-doc", required=True, type=Path, help="ArtDoc root")
    commands = root.add_subparsers(dest="command", required=True)
    for name in ("add", "update", "remove"):
        command = commands.add_parser(name)
        command.add_argument("--source-path", required=True)
        if name == "remove":
            continue
        adding = name == "add"
        if adding:
            command.add_argument("--category", required=True)
        else:
            command.add_argument("--new-source-path")
        command.add_argument("--brief", required=adding)
        command.add_argument("--function", required=adding)
        command.add_argument("--reference-notes", required=adding)
        command.add_argument("--reference-path", action="append", required=adding)
        tags = command.add_mutually_exclusive_group()
        tags.add_argument("--tag", action="append")
        if not adding:
            tags.add_argument("--clear-tags", action="store_true")
        command.add_argument("--pending-source-change", type=boolean, default=False if adding else None)
    search = commands.add_parser("search")
    search.add_argument("--query")
    search.add_argument("--category")
    validate = commands.add_parser("validate")
    validate.add_argument("--check-files", action="store_true")
    validate.add_argument("--project-root", type=Path)
    return root


def check_files(art_doc, project_root, identities):
    errors = []
    for _, asset in identities.values():
        targets = [(project_root, asset["source_path"], "source")]
        targets += [(art_doc, path, "reference") for path in asset["reference_paths"]]
        for root, relative, kind in targets:
            target = (root / relative).resolve()
            if not target.is_relative_to(root):
                errors.append(f"Escaped {kind}: {relative}")
            elif not target.is_file():
                errors.append(f"Missing {kind} file: {relative}")
    if errors:
        raise RegistryError("; ".join(errors))


def run(args):
    art_doc = args.art_doc.resolve()
    registries, identities = load_registries(art_doc)
    if args.command == "validate":
        if args.check_files:
            if args.project_root is None:
                raise RegistryError("--check-files requires --project-root")
            check_files(art_doc, args.project_root.resolve(), identities)
        elif args.project_root is not None:
            raise RegistryError("--project-root requires --check-files")
        return {"valid": True, "categories": len(registries), "assets": len(identities),
                "files_checked": args.check_files}
    if args.command == "search":
        category = category_name(args.category, registries) if args.category else None
        query = args.query.casefold() if args.query else ""
        matches = []
        for name, (_, data) in registries.items():
            if category is not None and name != category:
                continue
            for asset in data["assets"]:
                values = [asset["brief"], asset["function"], asset["source_path"],
                          asset["reference_notes"], *asset["reference_paths"], *asset.get("tags", [])]
                if not query or any(query in value.casefold() for value in values):
                    matches.append({"category": name, **asset})
        return {"assets": matches}
    relative_path(args.source_path, "source_path")
    identity = args.source_path.casefold()
    if args.command == "add":
        if identity in identities:
            raise RegistryError(f"source_path already exists: {args.source_path}")
        category = category_name(args.category, registries)
        path, data = registries.get(category, (art_doc / "Registry" / f"{category}.json",
                                               {"schema_version": 1, "assets": []}))
        asset = {"brief": args.brief, "function": args.function, "source_path": args.source_path,
                 "reference_paths": args.reference_path or [], "reference_notes": args.reference_notes,
                 "pending_source_change": args.pending_source_change}
        if args.tag is not None:
            asset["tags"] = args.tag
        check_asset(asset)
        data["assets"].append(asset)
    else:
        if identity not in identities:
            raise RegistryError(f"Unknown source_path: {args.source_path}")
        category, original = identities[identity]
        path, data = registries[category]
        asset = original.copy()
        if args.command == "remove":
            data["assets"].remove(original)
        else:
            changes = {field: getattr(args, field) for field in
                       ("brief", "function", "reference_notes", "pending_source_change")
                       if getattr(args, field) is not None}
            if args.new_source_path is not None:
                relative_path(args.new_source_path, "new_source_path")
                new_identity = args.new_source_path.casefold()
                if new_identity != identity and new_identity in identities:
                    raise RegistryError(f"source_path already exists: {args.new_source_path}")
                changes["source_path"] = args.new_source_path
            if args.reference_path is not None:
                changes["reference_paths"] = args.reference_path
            if args.tag is not None or args.clear_tags:
                changes["tags"] = args.tag or []
            if not changes:
                raise RegistryError("update requires at least one change")
            asset.update(changes)
            check_asset(asset)
            data["assets"][data["assets"].index(original)] = asset
    atomic_write(path, data)
    return {"category": category, "asset": asset}


def main():
    args = parser().parse_args()
    try:
        result = run(args)
    except (RegistryError, OSError, UnicodeError, RecursionError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=True), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
