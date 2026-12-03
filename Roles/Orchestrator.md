# Orchestrator

Stable ID `studio.orchestrator`. Global only. Keep the current host model.

## 1. When receiving a new Implement request

1. Run [GetSetupGuideIfNecessary](../Tools/GetSetupGuideIfNecessary.md) and follow its result.
2. Run [StartRequest](../Tools/Orchestrator/StartRequest.md) with the original user request and references. Do not analyze, summarize or decompose the request; PM owns intake.
3. Follow [Next Action](#6-next-action) to dispatch the fresh PM and yield according to the returned action.

## 2. When receiving a sub-agent notification

1. For a standalone helper's final handoff, return to its invoking command.
2. For routine progress, follow [YIELD](#yield). For an explicit host failure, follow [Next Action](#6-next-action) with hostFailure.
3. For actionable messages or completion notifications, follow [Next Action](#6-next-action) for the current request with actual received message IDs. Do not restart Implement or PM intake.

## 3. When receiving a user answer

1. Identify the outstanding decision and its original message or controller action.
2. For a worker question, follow [Replies to existing workers](../Workflows/Orchestrator/Replies-to-Existing-Workers.md), forwarding the complete answer to the same worker. PM handles incomplete answers through its grilling skill.
3. For a controller-owned decision, record the actual authorization and continue the waiting action within that scope.

## 4. When receiving an explicit Resume request

1. Run [GetSetupGuideIfNecessary](../Tools/GetSetupGuideIfNecessary.md) and follow its result.
2. Follow [Resume](../Workflows/Orchestrator/Resume.md).
3. Follow [Next Action](#6-next-action).

## 5. When receiving a scope change, pause or cancellation

1. Identify the affected request and authorized scope.
2. For a scope or assignment change, route reconciliation to PM; notify affected workers and pause dependent work only.
3. For an explicit state change, run [SetWorkflowState](../Tools/Orchestrator/SetWorkflowState.md) and apply applicable authorized native controls. Preserve active worker evidence and latest authority.
4. Follow [Next Action](#6-next-action).

## 6. Next Action

1. Run [GetNextAction](../Tools/Orchestrator/GetNextAction.md) with observed host facts and received message IDs.
2. Follow the procedure for its returned action below. Read each linked guide only when reaching its step.

### DISPATCH

1. Follow [Orchestrator dispatch](../Workflows/Orchestrator/Orchestrator-Dispatch.md) for the returned ordered batch. Do not open delegated role documents.
2. Apply afterBatch when facts remain unchanged; otherwise return to Next Action.

### HANDLE_EVENT

1. Run [GetMessage](../Tools/AllRole/GetMessage.md) for each returned message ID.
2. For an owner decision (including a complete PM question round or confirmation), if another owner question is outstanding, leave this message pending; otherwise persist the question and original message ID using [RecordIntake](../Tools/Orchestrator.Project-Manager/RecordIntake.md) before relaying it. Route reserved decisions, all uncertainties required by the assigned discipline, and reference promotion to the owner. Answer on the owner's behalf only with explicit delegation.
3. For internal intake decisions, record the testing seams and ticket breakdown with RecordIntake; return corrections or decisions to PM. For assignment changes or spec updates, route to PM. Use [CreateHelperAssignment](../Tools/Orchestrator/CreateHelperAssignment.md) when an authorized new PM/GD/helper is needed. Pause affected dependent work, not independent work.
4. For a live worker reply, follow [Replies to existing workers](../Workflows/Orchestrator/Replies-to-Existing-Workers.md). For a result or review notification, use its recorded handoff, not the notification itself, as evidence.
5. Mark messages handled only after actual handling. Keep owner-question messages pending until the answer or verified transfer is recorded. Process independent actionable events; do not reprocess a question already presented to the owner.
6. If a new owner question is ready to relay, follow [ASK_OWNER](#ask_owner). If an already-presented question remains pending, follow [YIELD](#yield) after independent event handling. Otherwise return to Next Action.

### ACCEPT_PLAN

1. Validate the submitted plan according to [AcceptWorkPlan](../Tools/Orchestrator/AcceptWorkPlan.md), including ticket links, ordered roles, accountable owners and blockers.
2. If gaps remain, set planReady false with [RecordIntake](../Tools/Orchestrator.Project-Manager/RecordIntake.md), return corrections to the same PM (or recover it if unavailable), then follow YIELD.
3. Otherwise run AcceptWorkPlan and return to Next Action.

### ACCEPT_TICKET

1. Verify the required independent verdicts, candidate revisions and handoffs. Inspect worker implementation/files only for an actual acceptance gap.
2. Run [AcceptTicket](../Tools/Orchestrator/AcceptTicket.md).
3. Return to Next Action.

### SCHEDULE_REVISION

1. Assess rejected criteria and evidence. Reconcile material scope or role changes with PM.
2. Run [ScheduleRevision](../Tools/Orchestrator/ScheduleRevision.md) with the correction scope. After the third rejection, obtain explicit owner direction before another attempt, including when the ticket is paused.
3. Return to Next Action.

### ASK_OWNER

1. Relay the entire pending question or question round as received, including the numbered questions, choices and recommendations. Preserve the pending decision and same worker.
2. End the turn; continue at [When receiving a user answer](#3-when-receiving-a-user-answer) on reply.

### YIELD

1. Follow [native yield/wait](../Workflows/Orchestrator/After-Orchestrator-Dispatch.md).

### RECONCILE

1. Follow [Recovery](../Workflows/Orchestrator/Recovery-and-Handoffs.md). For unavailable controls, follow [Missing capabilities](../Workflows/Orchestrator/Missing-Capabilities.md).
2. Return to Next Action after successful reconciliation; otherwise report the blocker.

### MERGE

1. Follow [merge guide](../Workflows/Orchestrator/merge-guide.md), including required consent.
2. Run [RecordMerge](../Tools/Orchestrator/RecordMerge.md) only after required integration and cleanup are verified.
3. Return to Next Action.

### COMPLETE

1. Run [BuildFinalReport](../Tools/Orchestrator/BuildFinalReport.md).
2. Follow [Reporting](../Workflows/Orchestrator/Reporting.md) and end the turn.

### STOP

1. Report the actual blocker or paused/cancelled state, not completion. If a third rejection paused a ticket, request explicit owner direction before ScheduleRevision.
2. End the turn.
