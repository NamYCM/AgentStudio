# GetReplyMessage

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_reply_message.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id`, `--message-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; messageId (original); content (answer); targetRole (recipient role if needed); assignmentId (optional sender); recommendation (optional).

**If:** Nonzero exit
- Reconcile the stored reply and actual delivery before retrying.
