# Studio workflow design

[Studio Workflow](../Workflows/Studio-Workflow.md) is authoritative. This map points to its design contracts:

- **Intake:** every Implement request starts fresh [PM intake](../Workflows/Project-Manager/Request-to-Feature.md): `grill-with-docs` → `to-spec` → `to-tickets`. Supply only the current request, required instructions and source references.
- **Delivery:** PM may spawn research workers and returns linked spec/tickets with accountable/contributing roles. Orchestrator returns incomplete assignments, exclusively dispatches/schedules delivery, and accepts independently reviewed results. Role selection, filename lookup and worker instructions have separate owners.
- **Gameplay:** [GD](../Workflows/Game-Design/Game-Design.md) outranks PM on gameplay and may update spec gameplay. Pause affected work until PM reconciles tickets/assignments and Orchestrator resumes it. Maintain scoped `GDDoc/` modules or link-only stubs to complete authoritative specs.
- **Art:** [Art context](../Workflows/Art/Art-Context.md) retains approved direction and searchable metadata in project ArtDoc. Inspect actual references before reuse/adapt/create; ask the owner about every uncertainty and promote references only with explicit approval. The tool edits JSON; coordinate source/reference synchronization separately.
- **Coordination:** [ticket dispatch](../Workflows/Orchestrator/Ticket-Dispatch.md) runs ready tickets concurrently and hands each ticket to one role at a time; independent functional/discipline reviews establish acceptance; checkpoints enable recovery. Standalone resume/status/maintenance reuse intake unless entered through Implement.
- **Setup:** operational commands automatically run initial/missing-configuration Setup, installing declared upstream skills and running their setup skill. Reuse skills without routine checks/updates; missing required skills block affected work pending manual Setup. Installed skills are an explicit bundling exception.
