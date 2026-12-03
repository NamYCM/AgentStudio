# Native yield/wait

Apply when the controller procedure reaches YIELD or directs waiting for a reply.

1. Preserve pending intake questions and confirmed decisions before yielding; update only changed state.
2. In verified Codex root normal mode, end the turn immediately with a brief non-completion status. Do not call wait_agent or poll. On other hosts or without verified wake support, use bounded native waits. On a timeout, wait again; silence alone does not justify a status request, file listing, diff inspection or liveness check.
3. On a native wake or user input, continue the matching trigger in [Orchestrator](../../../Roles/Orchestrator.md) using the existing request/session. Process each event once. Standalone helpers return to their invoking command.
