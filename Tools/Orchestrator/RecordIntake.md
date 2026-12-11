# RecordIntake

Record decisions at the actual intake stage boundary.

```powershell
python -B "<studio-root>/Tools/Orchestrator/record_intake.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; optional stage, planReady (controller may clear after returning plan gaps), confirmed (owner confirmation), testingSeams, ticketBreakdown, outstandingQuestion, answerAwaitingDelivery, summary, delegatedAuthority, decision (one record).

Record owner answers before forwarding. Store outstandingQuestion and answerAwaitingDelivery as objects with messageId and content; use null to clear a reconciled question/answer. Never invent consent.

**If:** Nonzero exit
- Inspect the intake record before retrying; never duplicate an owner decision.
