# HANDLE_EVENT

- Step 1: Retrieve returned messages.

  **For each:** Returned message ID
  - Run [GetMessage](../../AllRole/GetMessage.md).

- Step 2: Handle owner decisions, including a complete PM question round or confirmation.

  **If:** A different owner question is outstanding
  - Leave this message pending.

  **Else if:** An owner decision is ready to handle
  - Persist outstandingQuestion as an object with messageId and content using [RecordIntake](../../Orchestrator/RecordIntake.md) before relaying it. Reuse the saved question if already recorded but not yet relayed.

  Route reserved decisions, all uncertainties required by the assigned discipline, and reference promotion to the owner. Answer on the owner's behalf only with explicit delegation.

- Step 3: Handle internal intake, assignment and scope matters.

  **If:** Internal intake decision
  - Step 1: Record the testing seams and ticket breakdown with RecordIntake.
  - Step 2: Follow [Replies to existing workers](../../../Workflows/Orchestrator/Replies-to-Existing-Workers.md) to return corrections or decisions to PM.

  **If:** Assignment change or spec update
  - Route to PM.

  **If:** An authorized new PM/GD/helper is needed
  - Use [CreateHelperAssignment](../../Orchestrator/CreateHelperAssignment.md).

  Pause affected dependent work, not independent work.

- Step 4: Handle worker replies and handoffs.

  **If:** Another worker reply is required
  - Follow [Replies to existing workers](../../../Workflows/Orchestrator/Replies-to-Existing-Workers.md).

  **If:** Result or review notification
  - Use its recorded handoff, not the notification itself, as evidence.

- Step 5: Mark messages handled only after actual handling. Keep owner-question messages pending until the answer or verified transfer is recorded. Process independent actionable events; do not reprocess a question already presented to the owner.
- Step 6: Select the continuation.

  **If:** A new owner question is ready to relay
  - Follow [ASK_OWNER](AskOwner.md).

  **Else if:** An already-presented question remains pending
  - Follow [Next Action](../../../Roles/Orchestrator.md#6-next-action) with the actual deferred owner-message IDs after independent event handling.

  **Else:**
  - Return to [Next Action](../../../Roles/Orchestrator.md#6-next-action).
