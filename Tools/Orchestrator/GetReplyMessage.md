# GetReplyMessage

```powershell
python -B "<studio-root>/Tools/Orchestrator/get_reply_message.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id`, `--message-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; messageId (original); content (answer); targetRole (recipient role if needed); assignmentId (optional sender); recommendation (optional).

**If:** Exit 0 and status is `ok`
- Step 1: Send the returned `message` to the existing worker (use the returned recipient when present).
- Step 2: Verify delivery.
- Step 3: Mark the original message handled only afterward.

**Else:**
- Reconcile the stored reply and actual delivery before retrying.
