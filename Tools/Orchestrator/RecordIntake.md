# RecordIntake

Persist intake decisions at the actual stage boundary.

```powershell
python -B "<studio-root>/Tools/Orchestrator/record_intake.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; optional stage, planReady (controller may clear after returning plan gaps), confirmed (owner confirmation), testingSeams, ticketBreakdown, outstandingQuestion, answerAwaitingDelivery, summary, delegatedAuthority, decision (one record).

**Result:** Returns recordPath.

- Step 1: Record owner answer before forwarding.
- Step 2: After verified delivery, clear answerAwaitingDelivery. Use null to clear question/answer. Never invent consent.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Inspect the intake record before retrying; never duplicate an owner decision.
