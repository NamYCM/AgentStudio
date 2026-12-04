# RecordMerge

Record verified integration and selected cleanup, then mark Done.

```powershell
python -B "<studio-root>/Tools/Orchestrator/record_merge.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; evidence (per-repository integration/cleanup results or verified non-Git applicability).

**Result:** Returns COMPLETE. Only call after the merge guide is satisfied.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile recorded integration and request state before retrying.
