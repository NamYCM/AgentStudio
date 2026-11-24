# Request to feature

## Intake

1. For every user request through `studio-implement-task`, Orchestrator resolves setup and dispatches a fresh [PM](../Roles/Project-Manager.md) following the [spawn guide](spawn_sub_agent.md). Standalone status, resume and maintenance commands do not start this pipeline.
2. Supply only the current request, required instructions, roots/configuration and relevant source references. Use no-history dispatch (for example `fork_turns: "none"`). If isolation is unavailable, follow [Missing capabilities](Missing-Capabilities.md); do not inherit the chat silently.
3. For existing tasks, supply explicitly referenced current artifacts. Scope the spec to the current request; reuse approved coverage instead of duplicating work. Clarification answers/corrections remain in this PM session.
4. PM runs `grill-with-docs` to resolve intent and record terminology and decisions.
   - PM sends Orchestrator the current round of questions whose prerequisites are settled. Each question has its own number and a recommended answer that the user can accept with “yes.”
   - Orchestrator relays the round in a dedicated message to the user, preserving each PM question and its recommendation as a separate block. Keep the question numbers and wording, put each recommendation directly below its question, and separate the blocks as shown in `grilling`.
   - Wait for the user's reply and route answers back to the same PM by question number. PM follows up on unanswered decisions and forms the next round from the answers received. Once the open decisions are resolved, relay PM's request to confirm shared understanding and wait for confirmation before starting `to-spec`.
5. PM runs `to-spec` using the confirmed intent. Orchestrator relays the proposed testing seams in a separate checkpoint and returns the user's feedback to PM. Wait for the user to confirm the seams before PM publishes the spec.
6. PM runs `to-tickets` after the spec is published. Orchestrator relays the proposed dependency-ordered breakdown in a separate checkpoint and returns the user's feedback to PM. Wait for the user to approve the breakdown before PM publishes the tickets.
7. If explicitly instructed to proceed without questions, Orchestrator supplies answers and approvals at the corresponding stages and records delegated decisions. This does not authorize unrelated spending, destructive actions or public release.
8. Use configured tracker and document destinations. Local tickets are one file each under the authorized document root, overriding upstream `.scratch/` defaults. External tracker output still requires a local handoff linking published artifacts.

## Handoff and delivery

1. PM writes [PM-Handoff](../Templates/PM-Handoff.md) with the spec, tickets and [role assessment](Role-Assignment.md).
2. Orchestrator checks scope, references, dependencies, role coverage and checkpoint decisions. If incomplete, return corrections to PM; otherwise [dispatch ready delivery/review agents](spawn_sub_agent.md) under [Production](Production.md).
3. Orchestrator selects agent instances, configured tiers and scheduling. Changes to PM's role breakdown return to PM for reconciliation.
4. If GD finds a gameplay issue, it may update the gameplay spec within approved intent. Consequential decisions go through Orchestrator to the user. Pause affected work until PM reconciles tickets/assignments and required decisions/review are resolved.
