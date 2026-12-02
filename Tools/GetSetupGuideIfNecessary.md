# GetSetupGuideIfNecessary

Check deterministic Setup record requirements without reading Setup.md. Shares the schema validator with [SaveSetup](SaveSetup.md); never writes or refreshes Setup.json.

```powershell
python -B "<studio-root>/Tools/get_setup_guide_if_necessary.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8). Use actual values; do not read Python source.

**Parameters:** projectRoot (absolute); hostControlsChanged (true if actual observed controls/version/config changed).

**Result:** Returns READY or SETUP_REQUIRED with guidePath/reasons. If required, follow Setup only at this step. Host capability and consent checks still require actual observations.

**Error:** Exit 0 / `status: ok` succeeds; otherwise correct inputs or resolve the reported prerequisite before continuing; do not assume readiness.
