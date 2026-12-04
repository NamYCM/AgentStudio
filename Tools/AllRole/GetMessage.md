# GetMessage

Retrieve one message; optionally mark handled after verified handling.

```powershell
python -B "<studio-root>/Tools/AllRole/get_message.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--message-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; messageId; handled (optional true only after action/delivery).

**Result:** When reading, returns message content, type, routing, state and available recommendation/reply reference. A true blocking flag is included; absence means false. The supplied message ID identifies the record. With handled: true, returns only status after recording verified handling. Use stored content, not the notification alone.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile message state before retrying a handled update.
