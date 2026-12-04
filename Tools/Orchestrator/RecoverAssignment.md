# RecoverAssignment

Restore or release an interrupted assignment without losing history.

```powershell
python -B "<studio-root>/Tools/Orchestrator/recover_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId; mode (reuse, replace, or stop after confirmed cancellation/interruption); verifiedStopped (true only after verifying old worker stopped/unavailable, required for replace or stop); reason (actual evidence).

**Result:** Returns state.

**If:** Existing worker can be reused after reconciliation
- Step 1: Reuse it.

**Else:**
- Step 1: Dispatch replacement after reconciliation.

Never release an uncertain reservation blindly.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile the assignment and native worker state before retrying; do not release uncertain reservations.
