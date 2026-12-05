# GetSetupGuideIfNecessary

Check deterministic Setup record requirements and automatically migrate code-derivable fields through the shared Setup writer. Never manually inspect Setup configuration instead of calling this tool.

Before invocation, ensure a compatible Python 3.10+ interpreter is available. If unavailable, follow [Python prerequisite](../Setup/Python.md); stop if it cannot be satisfied.

```powershell
python -B "<studio-root>/Tools/get_setup_guide_if_necessary.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8). Use actual values; do not read Python source.

**Parameters:** projectRoot (absolute); hostControlsChanged (true if actual observed controls/version/config changed).

**Result:** Returns READY or SETUP_REQUIRED with a single guide instruction string. A new project returns Setup.md; existing records return only the necessary setup sections in dependency order. Newly created partial records also retain pending initial finalization; do not repeat already completed stages.

**If:** READY
- Continue without reading any setup guide.

**Else if:** SETUP_REQUIRED
- Step 1: Follow the returned guide string under the existing authorization. If it reports corrupt or unsupported configuration, stop and preserve the record.
- Step 2: Re-run this tool after repairs. Continue only when READY. Supply hostControlsChanged only for a newly observed change, not the same change after repair.

Host capability and consent checks require actual observations.

**If:** Exit 0 / `status: ok`
- Treat the tool call as successful.

**Else:**
- Correct inputs or resolve the reported prerequisite before continuing; do not assume readiness.
