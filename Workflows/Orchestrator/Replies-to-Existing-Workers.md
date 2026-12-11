# Replies to existing workers

**If:** Intake
- Run [RecordIntake](../../Tools/Orchestrator/RecordIntake.md) to save the complete answer and actual decisions before delivery. Store answerAwaitingDelivery as an object with messageId (original message ID) and content (exact answer).

**Else:**
- Run [GetReplyMessage](../../Tools/Orchestrator/GetReplyMessage.md) with the original message ID and meaningful internal reply or exact owner answer.

Use verified native delivery for [GetMessage](../../Tools/AllRole/GetMessage.md) completion.
