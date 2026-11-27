# Spawn a sub-agent

When the AgentStudio workflow spawns a sub-agent, name it `<role> <agent_name>`, using the assigned role’s display name, one space, and the agent’s individual name. Use the assigned individual name when provided, or choose one at spawn time. Put the full name in the assignment and use it as the host-visible name wherever supported. If the host restricts identifiers, adapt the identifier to its syntax. For example, `Engineering Ada` can use the identifier `engineering_ada`.

## Worker communication

Include a pointer to this section in every assignment, including fresh-context and nested spawns. Work silently and record progress in the ticket or checkpoint. Send an interim message only when a blocker or required decision forces a pause. State what is blocked and what answer or action will let work resume. On completion, release assigned resources and return one final response with the result, evidence link and release state. The final response is the handoff.

## Orchestrator dispatch

Workers own their in-progress file inspection, implementation and tests. Orchestrator handles received actionable events and required acceptance/dispatch work only.

**Planner:** In verified Codex event-driven mode, before fresh PM dispatch, delivery/review dispatch or rescheduling, follow [Invoke the dispatch planner](../Tools/Orchestration/Invoke-Plan.md). Apply its result through the entire batch and next action. Other hosts and nested controllers use [ticket dispatch](Production.md#ticket-dispatch) and bounded native waits.

## Replies to existing workers

Send answers directly to the assigned PM or other worker using native existing-agent messaging or follow-up. Skip the planner and spawn-slot checks for replies. On delivery failure, reconcile worker and message state before retrying. After delivery, handle any independent actionable events and schedule newly eligible work if needed. Otherwise continue the interrupted delivery step or batch. If woken only to reply, immediately yield again (resume the native wait in bounded mode).

## After Orchestrator dispatch

On `YIELD` in verified Codex root normal mode, follow [native wake](../Extensions/Codex/README.md#production): end the assistant turn immediately with a brief non-completion status. In other modes, dispatch all eligible work then use native bounded wait.

- On a **handoff**, route the reported result through [ticket dispatch](Production.md#ticket-dispatch).
- For a **worker question or blocker**, resolve the specific dependency or relay the decision to its owner.
- On a **new user instruction**, act within its scope and notify affected workers only when they need the change.
- On an **explicit host failure**, follow [Recovery](Recovery-and-Handoffs.md) for the affected assignment.
- After **routine progress**, ignore it and immediately yield again (or wait again in bounded mode), unless already handling a genuine event. After a bounded wait timeout, wait again. Silence alone never triggers a status request, file listing, diff inspection or liveness check.
- On native wake use current task/session and process each received event once; do not restart Implement or PM intake. Explicit owner questions remain pending until answered.
