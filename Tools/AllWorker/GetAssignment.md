# GetAssignment

Retrieve the compact context necessary to perform a recorded assignment.

```powershell
python -B "<studio-root>/Tools/AllWorker/get_assignment.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id`, `--assignment-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; assignmentId.

**Result:** Returns assignment (id, task; optional ticketId, inputs, expectedOutput, purpose, checkpoint and recovery), recordPath and available specPath. Ticket assignments also receive assignment.review (true means independent review; false means delivery), ticket title, criteria, documentPath, any blockers/integration owner, and priorResults with compact preceding summaries/verdicts and record paths. Relevant rejection findings, evidence and candidate revision are included for correction/re-review; reviewers receive available previous candidate revisions. Request-level assignments receive the original request and any references instead of ticket context. Recorded PM assignments also receive guidePath (relative to Studio root). Absent or empty optional fields are omitted. Operational identity, model and scheduling metadata are not part of worker output.

**If:** guidePath returned
- Step 1: Follow that selected procedure.

Read only relevant linked records/documents.

**If:** Interrupted work with saved checkpoint
- Step 1: Use the checkpoint to reconcile interrupted work.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Correct IDs or reconcile missing records; do not proceed without assignment context.
