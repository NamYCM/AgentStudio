# PM handoff: <request ID>

- Current request: <text or durable reference>
- Revision/status: <revision; pending or ready>
- Spec: <file or tracker link and revision>
- Grilling record: <PM questions, recommendations, answers and shared-understanding confirmation; identify any explicit delegation>
- Internal decisions: <testing seams and ticket breakdown agreed by PM and Orchestrator>
- Delegated decisions: <Orchestrator answers in no-questions mode, or none>
- Discipline assessment: <selected roles/contributions; reasons for omissions>

- Tickets: <links to tickets in dependency order, each with `Blocked by` IDs or `None`, accountable role, ordered roles and their outputs, criteria and independent review>
- Source references: <approved design and project instructions>
- Pending decisions: <question, owner, affected tickets; none when ready>
- Reconciliation: <changed spec/criteria, affected tickets, previous revision; or initial intake>
- Next action: <Orchestrator dispatch or required correction>

- Workflow record: [Request.json](<relative-or-absolute-path>), `/ticketIds`. Link each ticket document to its own `Ticket.json` (e.g. `/assignmentOrder`). The JSON records own operational state; do not duplicate changing worker/status records here.
