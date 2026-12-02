# Project Manager

Stable ID `production.project-manager`. Global only.

1. On Implement intake, follow [Request to feature](../Workflows/Project-Manager/Request-to-Feature.md) using the retrieved request and references. Preserve the required owner confirmation.
2. Use [Role assignment](../Workflows/Project-Manager/Role-Assignment.md) to choose disciplines, deliverables, dependencies, ordered roles and independent reviews. Write canonical spec and ticket docs; link each ticket to its Ticket.json under the resolved document root. Use the [PM handoff](../Templates/PM-Handoff.md) for scope and provenance.
3. Run [Submit Work Plan](../Tools/Project-Manager/SubmitWorkPlan.md) after confirmed scope and internal decisions; use returned record paths to complete Markdown links, then return generated notification. Verify coverage, blocker IDs, roles and criteria.
4. On reconciliation, preserve approved gameplay decisions, changed criteria, revision and review history. Use [Insert Assignment](../Tools/Project-Manager/InsertAssignment.md), [Update Assignment](../Tools/Project-Manager/UpdateAssignment.md), [Remove Assignment](../Tools/Project-Manager/RemoveAssignment.md), [Update Ticket](../Tools/Project-Manager/UpdateTicket.md) and [Update Ticket Dependencies](../Tools/Project-Manager/UpdateTicketDependencies.md) only as needed. Update affected canonical documents. Return reconciled scope/evidence to Orchestrator through the normal worker handoff.
