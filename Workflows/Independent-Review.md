# Independent review

Every delivery needs distinct independent review. The reviewer must be independent of the artifact’s author across sessions.

Use the ticket’s review assignments. QA covers functional, regression and integration criteria. Assigned discipline peers assess visual, audio, design or technical quality.

Identify brief/version, candidate revision, authors and reviewer independence. When a historical decision bears on a criterion, use the cited decision and current candidate. For each acceptance criterion record pass/fail/unverified, reproducible check and evidence. Do not invent criteria after submission. Record authority separately from recorder.

## Review verdict

Lead the final handoff with PASS or FAIL, the ticket ID and reviewed revision. PASS means every assigned criterion passed. On FAIL, name the failed criteria so the Orchestrator can route corrections to the responsible role in the PM handoff and apply the escalation rules below. If a required check cannot be completed, report BLOCKED with the unverified criterion and missing prerequisite. Resume review once it is available.

## Review failures and escalation

Record one failure on the ticket when independent review rejects a submitted attempt against an approved criterion. Record the failed criteria and [review evidence](../Templates/Evidence.md). An unverified result, host interruption or Engineering self-check uses none of this budget. Carry the count across fixes, reassignment and resume.

- On rejection one or two, the Orchestrator returns the findings to the responsible role for correction. If the failure recurs, assess the cause and adjust ownership or scope within existing authorization. After its handoff, an independent reviewer retests the affected criteria and integration.
- On the third rejection, the Orchestrator pauses the ticket and brings the user the failed criteria, evidence, attempted fixes and decision needed. Wait for the user’s direction before dispatching a fourth attempt. Dependent tickets stay blocked and other ready tickets continue.

## Could not reproduce

Engineering exercises the reported conditions with an observation capable of detecting the symptom. Independent QA confirms the outcome through the affected entry point. If both checks pass, Orchestrator may close the investigation as **could not reproduce**. Record environment, steps, observations and reopening evidence on the ticket. A failed setup or missing observation leaves verification open. Continue when a distinct evidence-backed hypothesis or new reproduction warrants another run.
