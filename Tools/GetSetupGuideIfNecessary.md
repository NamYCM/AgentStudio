# GetSetupGuideIfNecessary

Check deterministic Setup record requirements without reading Setup.md. Shares the schema validator with [SaveSetup](SaveSetup.md); never writes or refreshes Setup.json.

## Execute

1. Use Python 3.10+ and the resolved absolute Studio and document roots. Do not read Python source.
2. Supply the parameters below as UTF-8 JSON through stdin or a JSON input file under the authorized document root. The flags `--request-id`, `--ticket-id`, `--assignment-id`, `--message-id` may supply matching scalar IDs instead. Use actual values; no placeholder IDs in production.

**Parameters:** projectRoot (absolute); hostControlsChanged (true if actual observed controls/version/config changed).

```powershell
python -B "<studio-root>/Tools/get_setup_guide_if_necessary.py" --document-root "<document-root>" --input "<input-json-path>"
```

For stdin omit `--input` and pipe one JSON object (UTF-8; in Windows PowerShell 5.1 set the native pipeline encoding). For an ID-only call in an interactive terminal, use the scalar flags without JSON.

3. Parse one JSON object on stdout. Exit 0 and `status: ok` means success; nonzero / `status: error` means stop and correct or reconcile the reported problem. Do not assume a failed multi-record operation did not write any records.

**Result:** Returns READY or SETUP_REQUIRED with guidePath/reasons. If required, follow Setup only at this step. Host capability and consent checks still require actual observations.
