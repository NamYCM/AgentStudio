# CreateMessage

```powershell
python -B "<studio-root>/Tools/AllWorker/create_message.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId (optional sender); targetRole (defaults to Orchestrator); messageType; content (meaningful question, clarification or decision); recommendation (optional); blocking (boolean); replyTo (optional message ID).

**If:** Exit 0 and status is `ok`
- Send the returned `message` to parent/controller. Preserve full owner-facing questions when relaying.

**Else:**
- Reconcile the message record before retrying; a failed call may have stored it.
