# RecordIntake

Persist intake decisions at the actual stage boundary.

```powershell
python -B "<studio-root>/Tools/Orchestrator.Project-Manager/record_intake.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; optional stage, planReady (controller may clear after returning plan gaps), confirmed (owner confirmation), testingSeams, ticketBreakdown, outstandingQuestion, answerAwaitingDelivery, summary, delegatedAuthority, decision (one record).

**Result:** Returns recordPath. Record owner answer before forwarding, then clear answerAwaitingDelivery after verified delivery. Use null to clear question/answer. Never invent consent.

**Error:** Exit 0 / `status: ok` succeeds; otherwise inspect the intake record before retrying; never duplicate an owner decision.
