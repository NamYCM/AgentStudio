# GetAssignment

Retrieve the compact context necessary to perform a recorded assignment.

## Execute

1. Use Python 3.10+ and the resolved absolute Studio and document roots. Do not read Python source.
2. Supply the parameters below as UTF-8 JSON through stdin or a JSON input file under the authorized document root. The flags `--request-id`, `--ticket-id`, `--assignment-id`, `--message-id` may supply matching scalar IDs instead. Use actual values; no placeholder IDs in production.

**Parameters:** requestId; assignmentId.

```powershell
python -B "<studio-root>/Tools/AllRole/get_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

For stdin omit `--input` and pipe one JSON object (UTF-8; in Windows PowerShell 5.1 set the native pipeline encoding). For an ID-only call in an interactive terminal, use the scalar flags without JSON.

3. Parse one JSON object on stdout. Exit 0 and `status: ok` means success; nonzero / `status: error` means stop and correct or reconcile the reported problem. Do not assume a failed multi-record operation did not write any records.

**Result:** Returns assignment (id, task; optional ticketId, inputs, expectedOutput, purpose, checkpoint and recovery), recordPath and available specPath. Ticket assignments also receive assignment.review (true means independent review; false means delivery), ticket title, criteria, documentPath, any blockers/integration owner, and priorResults with compact preceding summaries/verdicts and record paths. Relevant rejection findings, evidence and candidate revision are included for correction/re-review; reviewers receive available previous candidate revisions. Request-level assignments receive the original request and any references instead of ticket context. Absent or empty optional fields are omitted. Read only relevant linked records/documents; use the saved checkpoint to reconcile interrupted work. Operational identity, model and scheduling metadata are not part of worker output.
