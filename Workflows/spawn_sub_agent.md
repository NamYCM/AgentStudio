# Spawn a sub-agent

Name the worker `<role display name> <individual name>`. Use the supplied individual name or choose one. Record the full name in the assignment and use it as the host-visible name where supported. Adapt the host identifier to its allowed syntax.

## Prepare the assignment

1. Resolve the assigned name or ID in the [role lookup](Role-Lookup.md) without opening the role files. Pass the resolved paths to the worker. For a specialization, include its parent role, competence, scope and additional source.
2. Select the configured Medium model and reasoning effort unless an explicit owner instruction or applicable role rule selects another tier. Use the lookup for global exceptions. For a worker-reported exception, reconcile the assignment against its cited condition. Record the exception and purpose. Validate the mapping and actual host controls. If unavailable, obtain a supported configuration or substitute decision under [Missing capabilities](Missing-Capabilities.md).
3. Use available host capacity up to three active workers across the Studio. Count PM, researchers and reviewers. Record the task, role, agent/session, deliverable, ownership, dependencies, acceptance criteria, reviewer, setup revision and configured model, effort and tier. Record observed settings or their unavailability.
4. Send the inputs for this assignment:
   - **Fresh PM intake** — Use no-history dispatch. Supply only the current request, required instructions, roots/configuration and relevant source references. If isolation is unavailable, block affected intake.
   - **New delivery or review** — Use fresh context. Pass the ticket, roots, candidate or prerequisite handoff, relevant sources and assignment-specific changes.
   - **Recovery replacement** — Pass the saved assignment and reconciled state.
5. Include the following instruction for a named role, substituting its paths: “Before substantive work, read your global role file and, if eligible and present, your exact-name local supplement. Record the paths and acknowledge the reads. Report an unreadable required source or conflicting rules. A conflict requires an explicit owner resolution or override.”
6. Pass a pointer to **Worker communication** below. Nested parents use bounded native waits for their children. A standalone helper’s parent owns the result, maintains independence and routes reserved decisions to the owner. On interrupted ownership follow [Recovery](Recovery-and-Handoffs.md).

## Worker communication

Work silently and record progress in the ticket or checkpoint. Send an interim message only when a blocker or required decision forces a pause. State what is blocked and what answer or action will let work resume. On completion, release assigned resources and return one final response with the result, evidence link and release state. The final response is the handoff.
