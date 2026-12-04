# Orchestrator

Stable ID `studio.orchestrator`. Global only. Keep the current host model.

## 1. When receiving a new Implement request

- Step 1: Run [GetSetupGuideIfNecessary](../Tools/GetSetupGuideIfNecessary.md) and follow its result.
- Step 2: Run [StartRequest](../Tools/Orchestrator/StartRequest.md) with the original user request and references. Do not analyze, summarize or decompose the request; PM owns intake.
- Step 3: Follow [Next Action](#6-next-action) to dispatch the fresh PM and yield according to the returned action.

## 2. When receiving a sub-agent notification

**If:** Standalone helper's final handoff
- Step 1: Return to its invoking command.

**Else if:** Routine progress
- Step 1: Follow [Yield](../Tools/ActionGuide/Orchestrator/Yield.md).

**Else if:** Explicit host failure
- Step 1: Follow [Next Action](#6-next-action) with hostFailure.

**Else if:** Actionable message or completion notification
- Step 1: Follow [Next Action](#6-next-action) for the current request with actual received message IDs. Do not restart Implement or PM intake.

## 3. When receiving a user answer

- Step 1: Identify the outstanding decision and its original message or controller action.
- Step 2: Route the answer.

  **If:** Worker question
  - Step 1: Follow [Replies to existing workers](../Workflows/Orchestrator/Replies-to-Existing-Workers.md), forwarding the complete answer to the same worker. PM handles incomplete answers through its grilling skill.

  **Else if:** Controller-owned decision
  - Step 1: Record the actual authorization and continue the waiting action within that scope.

## 4. When receiving an explicit Resume request

- Step 1: Run [GetSetupGuideIfNecessary](../Tools/GetSetupGuideIfNecessary.md) and follow its result.
- Step 2: Follow [Resume](../Workflows/Orchestrator/Resume.md).
- Step 3: Follow [Next Action](#6-next-action).

## 5. When receiving a scope change, pause or cancellation

- Step 1: Identify the affected request and authorized scope.
- Step 2: Apply each relevant condition.

  **If:** Scope or assignment change
  - Step 1: Route reconciliation to PM.

    **If:** A new helper is required
    - Step 1: Use [CreateHelperAssignment](../Tools/Orchestrator/CreateHelperAssignment.md).
  - Step 2: Notify affected workers and pause dependent work only.

  **If:** Explicit state change
  - Step 1: Run [SetWorkflowState](../Tools/Orchestrator/SetWorkflowState.md) and apply applicable authorized native controls.
  - Step 2: Preserve active worker evidence and latest authority.

- Step 3: Follow [Next Action](#6-next-action).

## 6. Next Action

- Step 1: Run [GetNextAction](../Tools/Orchestrator/GetNextAction.md) with observed host facts and received message IDs.
- Step 2: Follow the returned guidePath using the same tool result. Read only the selected guide.
