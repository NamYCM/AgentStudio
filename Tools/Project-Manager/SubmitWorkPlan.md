# SubmitWorkPlan

Save the initial PM handoff and ordered assignment records.

```powershell
python -B "<studio-root>/Tools/Project-Manager/submit_work_plan.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; specPath; handoffPath; disciplineAssessment; tickets (array). Each ticket: id, title, blockedBy (IDs), accountableRole, criteria, documentPath, integrationOwner (optional), assignments (ordered array). Each assignment: role, task, optional id, tier, tierReason, review (true for independent review, QA default), inputs, expectedOutput.

**Result:** Returns message, recordPath and ticketRecords (ID to exact JSON path).

- Step 1: Send the generated PLAN_SUBMITTED notification.
- Step 2: Insert actual relative Markdown links to the returned ticketRecords and request recordPath; use stable JSON pointers such as /assignmentOrder for specific fields.

  **If:** External tracker tickets
  - Step 1: Keep links in the local handoff.

Owner confirmation and internal decisions must already be recorded.

**If:** Exit 0 / `status: ok`
- Step 1: Treat the tool call as successful.

**Else:**
- Step 1: Reconcile plan readiness and written records before retrying; do not accept a partially written plan.
