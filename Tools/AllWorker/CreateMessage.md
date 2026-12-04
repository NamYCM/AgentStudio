# CreateMessage

Store AI-authored communication and generate compact native notification.

```powershell
python -B "<studio-root>/Tools/AllWorker/create_message.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId (optional sender); targetRole (defaults to Orchestrator); messageType; content (meaningful question, clarification or decision); recommendation (optional); blocking (boolean); replyTo (optional message ID).

**Result:** Returns message (the native notification containing the generated message ID).

- Step 1: Send the message to parent/controller, not an invented recipient. Preserve full owner-facing questions when relaying.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile the message record before retrying; a failed call may have stored it.
