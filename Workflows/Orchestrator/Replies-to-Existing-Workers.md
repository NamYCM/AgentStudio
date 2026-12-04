# Replies to existing workers

- Step 1: Prepare delivery.

  **If:** Intake
  - Step 1: Run [RecordIntake](../../Tools/Orchestrator/RecordIntake.md) to save the complete owner answer before delivery, with its original message ID and answerAwaitingDelivery. Record actual owner confirmation and internal decisions when applicable. Do not infer unanswered decisions.

- Step 2: Run [GetReplyMessage](../../Tools/Orchestrator/GetReplyMessage.md) with the original message ID and meaningful internal reply or exact owner answer. Send the returned notification to the existing native worker, without planner/spawn-slot checks.

  **If:** Delivery failure
  - Step 1: Reconcile message and worker state before retrying.

- Step 3: After verified delivery, run [GetMessage](../../Tools/AllRole/GetMessage.md) with handled: true for the original message.

  **If:** Intake
  - Step 1: Clear outstandingQuestion and answerAwaitingDelivery with RecordIntake after verified delivery; preserve the saved decisions.

  The receiver reads the reply and marks it handled after applying.

- Step 4: Select the continuation.

  **If:** Invoked during HANDLE_EVENT
  - Step 1: Return to that procedure.

  **Else if:** Independent actionable events remain
  - Step 1: Handle them through [Next Action](../../Roles/Orchestrator.md#6-next-action).

  **Else:**
  - Step 1: Follow [native yield/wait](../../Tools/ActionGuide/Orchestrator/Yield.md).
