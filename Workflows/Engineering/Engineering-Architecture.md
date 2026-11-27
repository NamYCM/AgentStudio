# Engineering architecture

## Request and dispatch

Use this path when a new system, substantial redesign or unresolved decisions across components require architectural design. An existing settled architecture that covers the task is sufficient: implement it with Medium regardless of feature size. Routine implementation choices stay with the implementing Engineer.

1. The Medium Engineer sends its assigning controller (Orchestrator) a compact request: the architectural problem, why the existing design is insufficient, source/document links, constraints, decisions needed, affected implementation and current checkpoint. Pause dependent implementation; continue only independent authorized work.
2. The controller checks the trigger and whether an accepted design already answers it. If covered, return that design and rationale to Medium. Otherwise return the worker’s request to PM if the architecture and peer-review handoffs are missing. From the reconciled ticket, [dispatch the architecture assignment](../Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/Orchestrator-Dispatch.md) with stable role ID `engineering`, architecture-design scope and the configured High model/effort. Record this role rule as the tier exception. Honor capacity and file ownership; missing High controls/mappings require the existing configuration/substitute decision, not a silent downgrade.
3. Specify the design artifact path in the task's existing document folder under the resolved project document root, normally `Engineering-Architecture.md` within that task folder. Name the implementation owner, design boundaries, acceptance criteria and independent technical reviewer. This requests engineering design within approved scope; reserved owner decisions still require owner resolution.

## High Engineer: design assignment

Read the approved brief, constraints, acceptance criteria and the requesting Engineer's checkpoint. Apply the selective reading rules in [Write Engineer Doc](Write-Engineer-Doc.md): read the available master index and relevant parts, then inspect relevant source/interfaces/tests. Missing code docs do not block design. Read this section only for the architecture assignment; preserve the original implementation ownership.

- Reuse established project architecture, terminology and interfaces where suitable. Resolve the named design decisions with the simplest sufficient structure. Separate confirmed constraints from assumptions; escalate material scope or product decisions through the controller.
- Apply SOLID to relevant boundaries: cohesive responsibilities, extension points justified by actual variation, substitutable implementations with explicit contracts, focused consumer interfaces, and dependency direction that separates policy from infrastructure. Explain meaningful tradeoffs rather than adding abstractions to satisfy a checklist.
- Choose established design patterns only for a concrete problem. Briefly identify the problem, chosen pattern, why it fits and its costs relative to a simpler option. Prefer existing project conventions when appropriate; no pattern quota.
- Use mathematical models or formulas when relevant to correctness, timing, capacity or performance. State assumptions, variables/units and how the result will be checked. Ground technical claims in inspected code, established contracts or appropriate primary references; label unverified assumptions.
- Make state ownership, data flow, lifecycle and failure behavior explicit where relevant. Define testable interfaces and seams so Medium can implement without rediscovering unresolved architecture.

Produce a concise design artifact with:

1. Scope, constraints and decisions resolved.
2. Component boundaries/responsibilities, source areas, interfaces and state/data flow.
3. Key design reasons, relevant SOLID considerations/patterns and tradeoffs.
4. Risks, assumptions and any unresolved decisions.
5. Ordered implementation slices, integration/migration needs and verification approach tied to acceptance criteria.

Use compact bullets, interface sketches or a small diagram only when useful. Link existing context instead of copying it. Deliver design rather than production implementation; do not publish proposed behavior as current implementation in `EngineerDoc/`. Return the artifact link and remaining decisions to the controller. The High designer does not recursively request another High designer or accept its own work.

## Review and return to Medium

The controller obtains [independent technical review](../Art.Engineering/Independent-Review.md) by a non-author, using configured Medium unless another explicit rule selects a tier. Review checks fit to the brief/current code, coherent interfaces and ownership, justified complexity, implementability, risks and verifiable acceptance criteria. Return findings for correction; the controller accepts only when required checks pass and blocking decisions are resolved. Routine technical acceptance stays with the controller; reserved decisions go to the owner.

Resume the original Medium Engineer with the accepted artifact/version, review outcome, resolved decisions and implementation scope. If unavailable, use the same-role Medium recovery path in [Recovery](../Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/Recovery-and-Handoffs.md). Medium reads the accepted design and relevant code context, implements and verifies it, and requests clarification through the controller if a material design flaw emerges. Routine details remain within Medium's authority. After implementation, update `EngineerDoc/` to describe actual code under [Write Engineer Doc](Write-Engineer-Doc.md). Preserve the design and review history in task records.
