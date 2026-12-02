# GetReplyMessage

Save meaningful AI-authored or exact owner reply and construct native notification.

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_reply_message.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id`, `--message-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; messageId (original); content (answer); targetRole (recipient role if needed); assignmentId (optional sender); recommendation (optional).

**Result:** Returns message (native notification) and recipient when known. Send to the existing worker using native messaging; reconcile delivery and mark the original message handled only afterward.

**Error:** Exit 0 / `status: ok` succeeds; otherwise reconcile the stored reply and actual delivery before retrying.
