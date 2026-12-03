# Orchestrator

Stable ID `studio.orchestrator`. Global only. Keep the current host model.

## 1. When receiving a new Implement request

1. Run [GetSetupGuideIfNecessary](../Tools/GetSetupGuideIfNecessary.md) and follow its result.
2. Run [StartRequest](../Tools/Orchestrator/StartRequest.md) with the original user request and references. Do not analyze, summarize or decompose the request; PM owns intake.
3. Follow [Next Action](#6-next-action) to dispatch the fresh PM and yield according to the returned action.

## 2. When receiving a sub-agent notification

1. For a standalone helper's final handoff, return to its invoking command.
2. For routine progress, follow [Yield](../Tools/ActionGuide/Orchestrator/Yield.md). For an explicit host failure, follow [Next Action](#6-next-action) with hostFailure.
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
2. For a scope or assignment change, route reconciliation to PM using [CreateHelperAssignment](../Tools/Orchestrator/CreateHelperAssignment.md) when a new helper is required; notify affected workers and pause dependent work only.
3. For an explicit state change, run [SetWorkflowState](../Tools/Orchestrator/SetWorkflowState.md) and apply applicable authorized native controls. Preserve active worker evidence and latest authority.
4. Follow [Next Action](#6-next-action).

## 6. Next Action

1. Run [GetNextAction](../Tools/Orchestrator/GetNextAction.md) with observed host facts and received message IDs.
2. Follow the returned guidePath using the same tool result. Read only the selected guide.
