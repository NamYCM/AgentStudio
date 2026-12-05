# GetSetupGuideIfNecessary

**If:** No compatible Python 3.10+ interpreter
- Follow [Python prerequisite](../Setup/Python.md). Stop if unavailable.

```powershell
python -B "<studio-root>/Tools/get_setup_guide_if_necessary.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path or one JSON object on stdin.

**Parameters:** projectRoot (absolute); hostControlsChanged (true only for a newly observed host controls/version/config change).

**If:** Nonzero exit or status is not `ok`
- Correct inputs or resolve the reported blocker.

**Else if:** action is `READY`
- Continue.

**Else if:** action is `SETUP_REQUIRED`
- Step 1: Follow the returned `guide` under existing authorization. Stop if instructed.
- Step 2: Re-run this tool after repairs; continue only when READY.
