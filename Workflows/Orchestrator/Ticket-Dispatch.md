# Ticket dispatch

Run [Get Next Action](../../Tools/Orchestrator/GetNextAction.md) with observed host facts and follow the returned action in [Orchestrator](../../Roles/Orchestrator.md). Dispatch only selected current roles; ticket dependencies, active reservations and ordered role handoffs are read by Python. For rejected reviews use [Schedule Revision](../../Tools/Orchestrator/ScheduleRevision.md); third rejection requires owner direction, and dependent tickets remain blocked. Do not manually reconstruct the dispatch snapshot.
