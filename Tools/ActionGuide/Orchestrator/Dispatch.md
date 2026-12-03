# Orchestrator dispatch

Execute the returned DISPATCH batch; do not open delegated role documents.

1. For each selected assignment ID, run [Get Spawn Sub Agent Message](../../Orchestrator/GetSpawnSubAgentMessage.md). This reserves a slot and builds role paths, model/effort and exact message without reading role rules.
2. Invoke the native isolated spawn with the returned parameters. On failure or uncertainty, follow [Recovery](Reconcile.md); do not repeat an uncertain spawn.
3. Run [Register Agent](../../Orchestrator/RegisterAgent.md) with the real worker ID and observed settings. Continue through the ordered batch while facts remain unchanged.
4. If facts changed, return to [Next Action](../../../Roles/Orchestrator.md#6-next-action); otherwise follow the returned afterBatchGuidePath using the same tool result.
