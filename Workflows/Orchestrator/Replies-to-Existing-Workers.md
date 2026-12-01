# Replies to existing workers

1. Run [Get Reply Message](../../Tools/Orchestrator/GetReplyMessage.md) with the original message ID and meaningful reply/owner answer. For intake save the numbered answer in [Record Intake](../../Tools/Orchestrator.Project-Manager/RecordIntake.md) before delivery.
2. Send the generated notification to the actual existing native worker. Skip planner/spawn-slot checks. On delivery failure reconcile message and worker state before retrying.
3. After verified delivery use [Get Message](../../Tools/AllRole/GetMessage.md) to mark the original handled; clear the intake answer awaiting delivery if applicable. The receiver reads the reply and marks it handled after applying.
4. Handle independent actionable events if any; otherwise yield or wait using [post-dispatch waiting](After-Orchestrator-Dispatch.md).
