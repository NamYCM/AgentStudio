# After Orchestrator dispatch

On `YIELD` in verified Codex root normal mode, end the assistant turn immediately with a brief non-completion status. Native worker messages wake the root. Keep the host running. In Plan mode, under an active goal that prevents yielding, or when wake support is unavailable, preserve state and use bounded waiting or recovery. In other modes, dispatch all eligible work then use native bounded wait.

- On a **handoff** during delivery, route the reported result through [ticket dispatch](Ticket-Dispatch.md).
- For a **worker question or blocker**, resolve the specific dependency or relay the decision to its owner. For a requested change to PM’s assigned roles, follow **Marshalling delivery** in `Roles/Orchestrator.md`.
- On a **new user instruction**, act within its scope and notify affected workers only when they need the change.
- On a standalone assignment handoff, return to the invoking command’s requested output.
- On an **explicit host failure**, follow [Recovery](Recovery-and-Handoffs.md) for the affected assignment.
- After **routine progress**, ignore it and immediately yield again (or wait again in bounded mode), unless already handling a genuine event. After a bounded wait timeout, wait again. Silence alone never triggers a status request, file listing, diff inspection or liveness check.
- On native wake use current task/session and process each received event once; do not restart Implement or PM intake. Explicit owner questions remain pending until answered.
