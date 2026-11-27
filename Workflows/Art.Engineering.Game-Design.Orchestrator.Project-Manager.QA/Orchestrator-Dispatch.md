# Orchestrator dispatch

Workers own their in-progress file inspection, implementation and tests. Orchestrator handles received actionable events and required acceptance/dispatch work only.

For the root Orchestrator in verified Codex event-driven mode, before fresh PM dispatch, delivery/review dispatch or rescheduling, follow [Invoke the dispatch planner](../../Tools/Orchestration/Invoke-Plan.md). Apply its result through the entire batch and next action. For other hosts or bounded mode, dispatch eligible work up to available capacity.

For each selected role, including PM, delivery workers, and reviewers:

1. Resolve the assigned role name or ID using the [role lookup](Role-Lookup.md) without opening the role files. For a specialization, use its parent role and include its competence, scope and additional source. Carry any applicable tier exception into the assignment.
2. [Spawn the sub-agent](spawn_sub_agent.md). In the spawn message, give the worker its exact global role path and tell it to read that file before starting work. For an eligible role, also give the exact local supplement path and tell the worker to read it if present. Ask the worker to record the paths it read and report any unreadable required source or conflicting rules. A conflict requires explicit owner resolution or override.
3. After the batch, apply [the post-dispatch waiting rules](After-Orchestrator-Dispatch.md).
