# Request to feature

## Intake

1. For every user request through `studio-implement-task`, Orchestrator resolves setup and dispatches a fresh [PM](../Roles/Project-Manager.md) following the [spawn guide](spawn_sub_agent.md). Standalone status, resume and maintenance commands do not start this pipeline.
2. Supply only the current request, required instructions, roots/configuration and relevant source references. Use no-history dispatch (for example `fork_turns: "none"`). If isolation is unavailable, follow [Missing capabilities](Missing-Capabilities.md); do not inherit the chat silently.
3. For existing tasks, supply explicitly referenced current artifacts. Scope the spec to the current request; reuse approved coverage instead of duplicating work. Clarification answers/corrections remain in this PM session.
4. PM runs `grill-with-docs` and looks up facts in the project. Use the following Studio relay for every decision that needs the user's judgment.
   - PM sends one ready `grilling` question to Orchestrator. Relay the full numbered question, title, body and any choices in a dedicated message. Place PM's recommended answer directly below it using the skill's ❓ / ➡️ format. Word the question so “yes” accepts that recommendation.
   - Wait for the user's answer and return it to the same PM by question number. PM revisits the remaining decisions in light of the answer and sends the next applicable question. Repeat until every open decision has an answer.
   - When the questions are exhausted, including when project facts settle all decisions, relay PM's summary and ask the user to confirm shared understanding once. Route corrections back to PM and incorporate them before proceeding. An explicit user instruction to delegate grilling lets Orchestrator answer on the user's behalf and record that delegation.
5. Once shared understanding is confirmed, proceed directly through `to-spec` and `to-tickets`. PM proposes testing seams and a ticket breakdown. Orchestrator resolves those skill checkpoints internally against the confirmed scope and records its decisions. Continue through handoff, delivery and independent review automatically within that scope.
6. Use configured tracker and document destinations. Local tickets are one file each under the authorized document root, overriding upstream `.scratch/` defaults. External tracker output still requires a local handoff linking published artifacts.

## Handoff and delivery

1. PM writes [PM-Handoff](../Templates/PM-Handoff.md) with the spec, tickets and [role assessment](Role-Assignment.md).
2. Orchestrator checks scope, references, dependencies, role coverage and checkpoint decisions. If incomplete, return corrections to PM; otherwise [dispatch ready delivery/review agents](spawn_sub_agent.md) under [Production](Production.md).
3. Orchestrator selects agent instances, configured tiers and scheduling. Changes to PM's role breakdown return to PM for reconciliation.
4. If GD finds a gameplay issue, it may update the gameplay spec within approved intent. Consequential decisions go through Orchestrator to the user. Pause affected work until PM reconciles tickets/assignments and required decisions/review are resolved.
