# SubmitWorkPlan

Save the initial PM handoff and ordered assignment records.

## Execute

1. Use Python 3.10+ and the resolved absolute Studio and document roots. Do not read Python source.
2. Supply the parameters below as UTF-8 JSON through stdin or a JSON input file under the authorized document root. The flags `--request-id`, `--ticket-id`, `--assignment-id`, `--message-id` may supply matching scalar IDs instead. Use actual values; no placeholder IDs in production.

**Parameters:** requestId; specPath; handoffPath; disciplineAssessment; tickets (array). Each ticket: id, title, blockedBy (IDs), accountableRole, criteria, documentPath, integrationOwner (optional), assignments (ordered array). Each assignment: role, task, optional id, tier, tierReason, review (true for independent review, QA default), inputs, expectedOutput.

```powershell
python -B "<studio-root>/Tools/Project-Manager/submit_work_plan.py" --document-root "<document-root>" --input "<input-json-path>"
```

For stdin omit `--input` and pipe one JSON object (UTF-8; in Windows PowerShell 5.1 set the native pipeline encoding). For an ID-only call in an interactive terminal, use the scalar flags without JSON.

3. Parse one JSON object on stdout. Exit 0 and `status: ok` means success; nonzero / `status: error` means stop and correct or reconcile the reported problem. Do not assume a failed multi-record operation did not write any records.

**Result:** Returns message, recordPath and ticketRecords (ID to exact JSON path). Send the generated PLAN_SUBMITTED notification. Insert actual relative Markdown links to the returned ticketRecords and request recordPath; use stable JSON pointers such as /assignmentOrder for specific fields. For external tracker tickets, keep links in the local handoff. Owner confirmation and internal decisions must already be recorded.
