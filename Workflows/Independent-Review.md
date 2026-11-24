# Independent review

Reviewers default to configured Medium under [Role contracts](Role-Contracts.md). A role-specific exception may request another configured tier. Every delivery needs distinct independent review; authors cannot independently review their own artifacts, even under a new session.

QA covers functional, regression and integration criteria. For bounded defects select reviewers under [Role assignment](Role-Assignment.md#bounded-defects). Assigned discipline peers cover visual, audio, design or technical quality when selected by [Role assignment](Role-Assignment.md). An artist's involvement in creation does not substitute for independent visual review.

Identify brief/version, artifact identity, authors and reviewer independence. For each acceptance criterion record pass/fail/unverified, reproducible check and evidence. Do not invent criteria after submission. Return findings to Orchestrator, who accepts only when all required checks pass. Record authority separately from recorder.

Preserve failed-review history across fixes and reassignment. After repeated failures, Orchestrator assesses the cause and revises ownership or scope within authorization; no automatic tier escalation or planning phase is required. Retest affected behavior and integration. Missing evidence stays unverified.

## Could not reproduce

Engineering exercises the reported conditions with an observation capable of detecting the symptom. Independent QA confirms the outcome through the affected entry point. If both checks pass, Orchestrator may close the investigation as **could not reproduce**. Record environment, steps, observations and reopening evidence on the ticket. A failed setup or missing observation leaves verification open. Continue when a distinct evidence-backed hypothesis or new reproduction warrants another run.
