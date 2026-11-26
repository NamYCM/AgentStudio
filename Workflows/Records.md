# Records and provenance

Resolve one document root: explicit authorized project/user override, then configured root, otherwise `<project-root>/AgentWorkspace/`. All generated briefs, status, evidence and checkpoints use it. Reusable Studio files stay inside the package. Code/assets use their authorized production locations.

The approved spec owns shared requirements. Each ticket owns its scope, blocker IDs, ordered role handoffs, criteria and resource order. Record the current state, worker and step, handoff evidence, review verdicts, failure count and next action on that ticket. Give each entry one writer at a time. Record decision authority, author, setup revision, configured/observed tier when available and reviewer independence once, then reference the entry.

## Intake checkpoint

Before tickets exist, the Orchestrator keeps the task's [request record](../Templates/Request.md) under the resolved document root and links it from the compact task index. Record the request and intake stage at dispatch, then the actual PM ID when assigned. Before every intake yield, bounded wait or owner question, update the stage, numbered outstanding question, prior decisions and any answer awaiting delivery. Save an owner answer before forwarding it and record successful delivery afterward. At accepted PM handoff, link the handoff and tickets and mark intake complete.

## Delivery records

PM handoff links approved tickets and intake decisions. Shared status indexes tickets and records task-wide integration decisions. On interruption, the current owner records pending operations, changes and the next safe action on the ticket. Link a separate checkpoint only when recovery needs additional detail. Resume from the ticket and latest unfinished action under [Recovery](Recovery-and-Handoffs.md).
