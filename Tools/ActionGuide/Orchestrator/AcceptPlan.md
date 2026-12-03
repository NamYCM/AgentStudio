# ACCEPT_PLAN

1. Validate the submitted plan according to [AcceptWorkPlan](../../Orchestrator/AcceptWorkPlan.md), including ticket links, ordered roles, accountable owners and blockers.
2. If gaps remain, set planReady false with [RecordIntake](../../Orchestrator.Project-Manager/RecordIntake.md), return corrections to the same PM (or recover it if unavailable), then follow [Yield](Yield.md).
3. Otherwise run AcceptWorkPlan and return to [Next Action](../../../Roles/Orchestrator.md#6-next-action).
