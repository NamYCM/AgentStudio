# Native yield/wait

Apply when the controller procedure reaches YIELD or directs waiting for a reply.

- Step 1: Preserve pending intake questions and confirmed decisions before yielding; update only changed state.
- Step 2: Wait according to host capabilities.

  **If:** Verified Codex root normal mode
  - Step 1: End the turn immediately with a brief non-completion status. Do not call wait_agent or poll.

  **Else:**
  - Step 1: Use bounded native waits.

    **While:** A wait times out
    - Step 1: Wait again.

    Silence alone does not justify a status request, file listing, diff inspection or liveness check.

- Step 3: On a native wake or user input, process each event once.

  **If:** Standalone helper
  - Step 1: Return to its invoking command.

  **Else:**
  - Step 1: Continue the matching trigger in [Orchestrator](../../../Roles/Orchestrator.md) using the existing request/session.
