# Example: board effects and playback speed

PM records three tickets in the `to-tickets` handoff. A and B use existing event interfaces and have disjoint ownership.

| Ticket | Blocked by | Ordered handoffs |
|---|---|---|
| A · Board effect direction | None | Art/UX delivers motion, intensity and reduced-motion requirements → independent Art/UX peer reviews the direction. |
| B · Playback speed | None | Engineering implements the clock controls → independent QA verifies speed continuity, skip and restart. |
| C · Render board effects | A | Engineering implements the accepted direction against existing events → independent Art/UX peer reviews the visible result → QA verifies behavior and reduced motion. |

1. Dispatch Art/UX on A and Engineering on B. When A’s author hands off, dispatch A’s reviewer. B keeps its own worker.
2. When the Orchestrator accepts A, C becomes eligible. If B is still in QA, C’s Engineer can start as soon as the required resources and a worker slot are available.
3. If A’s review rejects the direction, C stays blocked. Follow [review failures and escalation](Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/Review-Failures-and-Escalation.md) on A while B continues.
