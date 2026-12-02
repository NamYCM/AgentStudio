# After Orchestrator dispatch

Preserve pending intake questions and confirmed decisions in the recorded intake before yielding; update only changed state. On `YIELD` in verified Codex root normal mode, end your turn immediately with a brief non-completion status after dispatch (don't just use wait_agent, but turn off, the sub agent worker will wake you up later when necessary).

- On a **handoff** during delivery, run [Get Next Action](../../Tools/Orchestrator/GetNextAction.md) and apply its action. A native notification is not itself acceptance.
- For a **worker question or blocker**, resolve the specific dependency or relay the decision to its owner. For a requested change to PM’s assigned roles, follow HANDLE_EVENT in [Orchestrator](../../Roles/Orchestrator.md).
- On a **new user instruction**, act within its scope and notify affected workers only when they need the change.
- On a standalone assignment handoff, return to the invoking command’s requested output.
- On an **explicit host failure**, follow [Recovery](Recovery-and-Handoffs.md) for the affected assignment.
- After **routine progress**, ignore it and immediately yield again (or wait again in bounded mode), unless already handling a genuine event. After a bounded wait timeout, wait again. Silence alone never triggers a status request, file listing, diff inspection or liveness check.
- On native wake use current task/session and process each received event once; do not restart Implement or PM intake. Explicit owner questions remain pending until answered.
