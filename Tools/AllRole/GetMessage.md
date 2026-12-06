# GetMessage

```powershell
python -B "<studio-root>/Tools/AllRole/get_message.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--message-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; messageId; handled (optional true only after action/delivery); deliveredReplyId (optional, only with handled=true after verified native delivery of the matching reply; completes the original message and matching intake fields).

**If:** Nonzero exit
- Reconcile message state before retrying a handled update.
