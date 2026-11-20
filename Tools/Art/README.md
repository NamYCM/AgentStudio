# Art registry CLI

`art_registry.py` is a Python 3.10+ standard-library tool for approved ArtDoc
reference metadata. It is portable with a copied or renamed Studio; all roots are
explicit. It writes registry JSON only. It never edits Markdown, copies or
deletes assets, generates previews, or determines approval.

Use the project asset as the authoritative source. Only assets or batches
explicitly approved by the human belong in the reference registry. An entry is
not evidence that a later source edit is approved.

## Layout and schema

Pass the resolved document root's `ArtDoc` directory through global `--art-doc`
**before** the command. Registries live in `ArtDoc/Registry/<category>.json`:

```json
{
  "schema_version": 1,
  "assets": [
    {
      "brief": "Approved blue shield",
      "function": "Inventory equipment icon",
      "source_path": "Assets/UI/shield.png",
      "reference_paths": ["References/equipment/shield.png"],
      "reference_notes": "Approved silhouette and palette",
      "tags": ["shield", "blue"],
      "pending_source_change": false
    }
  ]
}
```

All shown asset fields except `tags` are required. `brief` and `function` are
nonempty, non-whitespace strings; `reference_notes` may be empty. `reference_paths`
must contain at least one approved reference under the literal `References/`
prefix. Shared references may cross category folders. `tags` is an array of
nonempty, non-whitespace strings and may be empty. `pending_source_change` is a JSON
boolean. Unknown fields, including `id`, are rejected. Empty registries are valid.

`source_path` identifies an entry across every category. Source paths are
project-relative; reference paths are ArtDoc-relative. Paths use forward slashes
and cannot be absolute, contain traversal/empty components, or use unsafe Windows
filename characters or reserved device names. Case-only source aliases are the
same identity. Lookups use the whole path, never a basename, prefix, or query.
Categories are chosen as needed, using a portable filename stem; there is no
fixed list. An existing category's spelling is preserved for case-only inputs.
Two files with case-only category names are an error.

## Commands

Replace `python` and roots for the current environment. These examples work from
the project root, but no command depends on the current directory beyond the
explicit relative arguments.

```powershell
python AgentStudio/Tools/Art/art_registry.py --art-doc AgentWorkspace/ArtDoc add --category equipment --source-path Assets/UI/shield.png --brief "Approved blue shield" --function "Inventory equipment icon" --reference-path References/equipment/shield.png --reference-notes "Approved silhouette and palette" --tag shield --tag blue
python AgentStudio/Tools/Art/art_registry.py --art-doc AgentWorkspace/ArtDoc search --query shield
python AgentStudio/Tools/Art/art_registry.py --art-doc AgentWorkspace/ArtDoc search --category equipment
python AgentStudio/Tools/Art/art_registry.py --art-doc AgentWorkspace/ArtDoc update --source-path Assets/UI/shield.png --pending-source-change true
python AgentStudio/Tools/Art/art_registry.py --art-doc AgentWorkspace/ArtDoc update --source-path Assets/UI/shield.png --new-source-path Assets/UI/shield-blue.png
python AgentStudio/Tools/Art/art_registry.py --art-doc AgentWorkspace/ArtDoc validate --check-files --project-root .
python AgentStudio/Tools/Art/art_registry.py --art-doc AgentWorkspace/ArtDoc remove --source-path Assets/UI/shield-blue.png
```

- `add` requires category, source path, brief, function, reference notes and at
  least one `--reference-path`.
  Repeat `--reference-path` and `--tag` for multiple values. Omitted tags remain
  absent. Pending defaults to `false`; callers
  remain responsible for human approval before adding.
- `update` requires the existing source path and at least one change. It accepts
  `--brief`, `--function`, `--reference-notes`, `--new-source-path`,
  `--pending-source-change true|false`, repeatable `--reference-path` and `--tag`.
  Supplied reference/tag lists **replace** the old list. `--clear-tags` explicitly
  stores an empty tag list and conflicts with `--tag`. Reference lists cannot be
  cleared: missing/unreadable previews remain pending outside the registry.
  Untouched fields remain unchanged.
- `remove` removes the exact source entry, leaving an empty category JSON when
  appropriate. It does not delete source files or reference copies.
- `search` returns `{"assets": [...]}` with each record's category. Optional
  `--query` performs case-insensitive substring matching in metadata strings:
  brief, function, source/reference paths, notes and tags. Optional `--category`
  limits categories. Omitting both returns all records. Search never opens images
  or other asset contents; visually inspect candidates before reuse decisions.
- `validate` checks every registry's schema and global source uniqueness.
  `--check-files --project-root ...` additionally reads filesystem metadata to
  report missing source/reference files and resolved targets escaping their root
  through links. Both flags must be used together. It does not inspect file
  formats or infer visual correctness. All commands load and validate all
  registries before any mutation; an unrelated malformed category blocks writes.

Successful commands return ASCII-escaped JSON on stdout and exit `0`, preserving
Unicode values even when Windows stdout uses a legacy code page. Registry files
are UTF-8. Mutations return the
category and complete affected record (including the removed record). Operational
errors return JSON on stderr and exit `1`; invalid CLI usage exits `2` with
argparse help. A missing Registry directory is treated as an empty registry and
is created only by `add`. Read commands never bootstrap ArtDoc or write anything.

## Approval and file operation ordering

Before additions, source edits, renames, category transfers or deletions, follow
[Art synchronization](../../Workflows/Art-Context.md#4-synchronize-approved-references).
It defines owner approval, copy/JSON ordering, checkpoints, rollback and shared-reference protection.
For discovery, creation or unsupported previews, follow the earlier steps in that workflow.
There is no category-move command or cross-category transaction.

## Integrity and interrupted work

One coordinated writer at a time is a workflow precondition. This tool offers
no locking or concurrent-writer guarantee. Every mutation validates inputs and
existing data, writes complete UTF-8 JSON to a temporary file in Registry,
flushes/fsyncs it, then uses `os.replace` for one-file atomic replacement. Registry
symlinks and escaped registry targets are rejected. Failed validation leaves
existing JSON byte-for-byte intact. Replacement errors leave the old file in
place. Temporary JSON content uses `.art-registry-*.tmp` filenames and is cleaned
on ordinary failure; sudden termination may leave these ignored files. The tool
never cleans unrelated or abandoned files automatically.

For interrupted operations or external changes, follow
[Art synchronization](../../Workflows/Art-Context.md#4-synchronize-approved-references)
and [completion checks](../../Workflows/Art-Context.md#5-verify-completion).
External edits are not tracked automatically; `--check-files` detects missing or
escaped files, not changed bytes, approval or appearance.
