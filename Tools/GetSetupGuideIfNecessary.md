# GetSetupGuideIfNecessary

Check deterministic Setup record requirements without writing or refreshing Setup.json. Never manually inspect Setup configuration instead of calling this tool.

Before invocation, ensure a compatible Python 3.10+ interpreter is available. If unavailable, follow the Python prerequisite in [Setup](../Setup.md); stop if it cannot be satisfied.

```powershell
python -B "<studio-root>/Tools/get_setup_guide_if_necessary.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8). Use actual values; do not read Python source.

**Parameters:** projectRoot (absolute); hostControlsChanged (true if actual observed controls/version/config changed).

**Result:** Returns READY or SETUP_REQUIRED with guidePath/reasons.

**If:** READY
- Step 1: Continue without reading Setup.md.

**Else if:** SETUP_REQUIRED
- Step 1: Follow the returned guide under the existing authorization.
- Step 2: Wait for verified Setup completion before continuing.

Host capability and consent checks require actual observations.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Correct inputs or resolve the reported prerequisite before continuing; do not assume readiness.
