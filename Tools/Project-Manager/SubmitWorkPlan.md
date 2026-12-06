# SubmitWorkPlan

```powershell
python -B "<studio-root>/Tools/Project-Manager/submit_work_plan.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](../CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one JSON object on stdin (UTF-8); matching scalar flags `--request-id` may supply IDs. Use actual values; do not read Python source.

**Parameters:** requestId; specPath; handoffPath; disciplineAssessment; tickets (array). Each ticket: id, title, blockedBy (IDs), accountableRole, criteria, documentPath, integrationOwner (optional), assignments (ordered array). Each assignment: role, task, optional id, tier, tierReason, review (true for independent review, QA default), inputs, expectedOutput.

Owner confirmation and internal decisions must already be recorded.

Use stable JSON pointers such as /assignmentOrder for specific fields; keep external tracker links in the local handoff.

**If:** Nonzero exit
- Reconcile plan readiness and written records before retrying; do not accept a partially written plan.
