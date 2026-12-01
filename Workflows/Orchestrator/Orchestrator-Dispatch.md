# Orchestrator dispatch

For a workflow DISPATCH batch:

1. For each selected assignment ID, run [Get Spawn Sub Agent Message](../../Tools/Orchestrator/GetSpawnSubAgentMessage.md). This reserves a slot and builds role paths, model/effort and exact message without reading role rules.
2. Invoke the native isolated spawn with the returned parameters. On failure or uncertainty, follow [Recovery](Recovery-and-Handoffs.md); do not repeat an uncertain spawn.
3. Run [Register Agent](../../Tools/Orchestrator/RegisterAgent.md) with the real worker ID and observed settings. Continue through the ordered batch. If facts change, replan; otherwise apply afterBatch.
4. Follow [post-dispatch waiting](After-Orchestrator-Dispatch.md) for YIELD.

For Setup bootstrap, standalone maintenance/status helpers and nested helpers that do not belong to a production request, use the [standalone spawn instructions](spawn_sub_agent.md#standalone-helpers). Do not create a production request for standalone work. Count all workers in observed capacity.
