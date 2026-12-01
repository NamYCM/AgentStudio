# RecordIntake

Persist intake decisions at the actual stage boundary.

## Execute

1. Use Python 3.10+ and the resolved absolute Studio and document roots. Do not read Python source.
2. Supply the parameters below as UTF-8 JSON through stdin or a JSON input file under the authorized document root. The flags `--request-id`, `--ticket-id`, `--assignment-id`, `--message-id` may supply matching scalar IDs instead. Use actual values; no placeholder IDs in production.

**Parameters:** requestId; optional stage, planReady (controller may clear after returning plan gaps), confirmed (owner confirmation), testingSeams, ticketBreakdown, outstandingQuestion, answerAwaitingDelivery, summary, delegatedAuthority, decision (one record).

```powershell
python -B "<studio-root>/Tools/Orchestrator.Project-Manager/record_intake.py" --document-root "<document-root>" --input "<input-json-path>"
```

For stdin omit `--input` and pipe one JSON object (UTF-8; in Windows PowerShell 5.1 set the native pipeline encoding). For an ID-only call in an interactive terminal, use the scalar flags without JSON.

3. Parse one JSON object on stdout. Exit 0 and `status: ok` means success; nonzero / `status: error` means stop and correct or reconcile the reported problem. Do not assume a failed multi-record operation did not write any records.

**Result:** Returns recordPath. Record owner answer before forwarding, then clear answerAwaitingDelivery after verified delivery. Use null to clear question/answer. Never invent consent.
