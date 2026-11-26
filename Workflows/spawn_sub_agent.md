# Spawn a sub-agent

When the AgentStudio workflow spawns a sub-agent, name it `<role> <agent_name>`, using the assigned role’s display name, one space, and the agent’s individual name. Use the assigned individual name when provided, or choose one at spawn time. Put the full name in the assignment and use it as the host-visible name wherever supported. If the host restricts identifiers, adapt the identifier to its syntax. For example, `Engineering Ada` can use the identifier `engineering_ada`.

## After Orchestrator dispatch

Workers own their in-progress file inspection, implementation and tests. Orchestrator handles received actionable events and required acceptance/dispatch work only. In verified Codex event-driven mode use the [dispatch planner](../Tools/Orchestration/README.md) for each fresh PM, PM follow-up, delivery/review batch and rescheduling event. It returns the ordered batch of ready assignments respecting dependencies, shared resources and capacity. Prepare assignments, spawn every selected worker and record actual IDs before yielding; never sleep after the first of multiple selected assignments. Use afterBatch directly if all dispatches succeeded and state did not change; otherwise handle changed state and replan.

When the decision is `YIELD`, in verified Codex root normal mode **end the current assistant turn immediately** with a brief non-completion status (e.g. AgentStudio: awaiting PM handoff). Do not call wait_agent, poll, shell sleep, investigate, plan ahead or use a goal to keep the turn active. Native worker messages/completion resume the same controller. If no eligible dispatch exists but active workers remain, yield even without a new spawn. ASK_OWNER relays the pending question and ends the turn. STOP requires actual acceptance or blocker reporting; it never implies completion. For other hosts, unverified/disabled native wake, or nested controllers waiting on children, dispatch all eligible work then use native bounded wait. Follow [Codex extension](../Extensions/Codex/README.md#production) for capability/recovery limits.

- On a **handoff**, review the result and the evidence needed for the decision. Dispatch the next eligible work.
- For a **worker question or blocker**, resolve the specific dependency or relay the decision to its owner.
- On a **new user instruction**, act within its scope and notify affected workers only when they need the change.
- On an **explicit host failure**, follow [Recovery](Recovery-and-Handoffs.md) for the affected assignment.
- After **routine progress**, ignore it and immediately yield again (or wait again in bounded mode), unless already handling a genuine event. After a bounded wait timeout, wait again. Silence alone never triggers a status request, file listing, diff inspection or liveness check.
- Workers send native messages for actual questions/blockers and final handoffs, not routine progress. On native wake use current task/session and process each received event once; do not restart Implement or PM intake. Explicit owner questions remain pending until answered.
