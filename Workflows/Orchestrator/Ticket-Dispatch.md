# Ticket dispatch

1. At PM handoff or resume, read each ticket’s `Blocked by` issue IDs and ordered role handoffs. Return missing assignments, unresolved blocker references or dependency cycles to PM for correction.
2. Select unfinished, authorized tickets with no active worker. A ticket is ready when the Orchestrator has accepted every issue in `Blocked by` (or the list is empty) and the next role has its inputs. For eligible tickets, [dispatch the ready batch](Orchestrator-Dispatch.md).
3. On each ticket, dispatch only the current role. At handoff the worker records its output or blocker and ends the assignment. The Orchestrator assigns the next role listed on the ticket. For reviewer handoffs, act on the [reported verdict](../Art.Orchestrator/Review-Verdict.md). On rejection, follow [review failures and escalation](../Art.Orchestrator.QA/Review-Failures-and-Escalation.md).
4. Recheck the tickets after each handoff, acceptance or change in blockers or capacity. Start newly eligible work as soon as a slot is available, even while other tickets are running. Record the dependency or capacity limit for work that must wait.

Agree needed event/data interfaces and asset parameters before dependent integration. Name the integration owner. Art/UX owns visual judgment even when Engineering writes procedural effects. Audio joins when sound feedback is in scope. GD owns gameplay above PM and may update spec gameplay. Pause affected work until PM reconciles tickets/assignments and Orchestrator resumes it.
