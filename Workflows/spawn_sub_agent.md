# Spawn a sub-agent

When the AgentStudio workflow spawns a sub-agent, name it `<role> <agent_name>`, using the assigned role’s display name, one space, and the agent’s individual name. Use the assigned individual name when provided, or choose one at spawn time. Put the full name in the assignment and use it as the host-visible name wherever supported. If the host restricts identifiers, adapt the identifier to its syntax. For example, `Engineering Ada` can use the identifier `engineering_ada`.

## After Orchestrator dispatch

Dispatch all independent [ready tickets](Production.md#ticket-dispatch) that fit available capacity and resources. Then wait for a worker or owner event. Workers own their in-progress file inspection, implementation and tests.

- On a **handoff**, review the result and the evidence needed for the decision. Dispatch the next eligible work.
- For a **worker question or blocker**, resolve the specific dependency or relay the decision to its owner.
- On a **new user instruction**, act within its scope and notify affected workers only when they need the change.
- On an **explicit host failure**, follow [Recovery](Recovery-and-Handoffs.md) for the affected assignment.
- After **routine progress or a wait timeout**, wait again. Silence alone never triggers a status request, file listing, diff inspection or liveness check.
