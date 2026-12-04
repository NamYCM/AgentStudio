# Role assignment

Use the selection and review criteria below to assign each ticket by role name or stable ID.

## Bounded defects

**If:** Existing design defines observable behavior
- Step 1: Assign one engineer per independent defect and independent QA.

**If:** Code fix restores an established appearance or behavior
- Step 1: Engineering implements the fix.
- Step 2: QA verifies the visible result against the accepted direction.

**If:** Investigation reveals an asset change or open visual choice
- Step 1: PM updates the ticket under the Art criteria below.
- Step 2: Orchestrator dispatches Art/UX.

**If:** Unsettled gameplay
- Step 1: Add Game Design.

**If:** Shared contract, architectural change or high-impact failure warrants it
- Step 1: Add a separate test author or technical reviewer.

## Required discipline assessment

**For each:** Task
- Step 1: Briefly assess Game Design, Art/UX, Engineering, Audio, Narrative, Release and QA.
- Step 2: Record selected roles with deliverables and mark unnecessary contributions with a short reason. Existing accepted contributions may satisfy a dependency if identified explicitly. Do not create empty assignments. Technical implementation does not substitute for creative ownership.

- Step 3: Agree needed event/data interfaces and asset parameters before dependent integration. Name the integration owner. Art/UX owns visual judgment even when Engineering writes procedural effects. Audio joins when sound feedback is in scope. GD owns gameplay above PM and may update spec gameplay.

| Role | Stable ID | Select when / responsibility | Required collaboration and review |
|---|---|---|---|
| Orchestrator | `studio.orchestrator` | Controller for authorized Studio delivery | Receives the PM handoff and accepts independently reviewed work |
| Project Manager | `production.project-manager` | Implement intake and ticket reconciliation | Owns the spec, tickets, role breakdown and handoff to Orchestrator |
| Production | `production.producer` | Product/business alignment, external milestones or release commitments | Owner, PM and Orchestrator for scheduling; independent peer review of authored deliverables |
| Game Design | `design.game-design` | New/changed features, mechanics, balance, player goals, progression or content behavior; conflicts, undocumented edge cases and gameplay clarification from any worker | Orchestrator routes questions and human decisions; GD may update spec gameplay, then PM reconciles affected tickets/assignments before Orchestrator resumes work; Engineering and QA consume canonical answers; Art/UX and Audio retain feedback ownership; independent design peer reviews quality, with evidence for fun/balance claims |
| Art | `art` | Select when the task creates or updates an art asset, or requires a decision about how the game should look. Include UI layout, animation, lighting and effects rendered in code. | Direction and visual review for new or changed visual decisions, including procedural/CSS effects without new artwork; every Art uncertainty goes to the owner through Orchestrator; Engineering implements code; independent Art/UX peer reviews quality; owner explicitly approves reference promotion |
| Engineering | `engineering` | Code, timing, interfaces, performance, build systems, technical integration; architecture design within assigned scope | Escalate blockers and out-of-scope decisions to the appropriate role; route newly discovered art work under the Art criteria above; GD for unclear gameplay; QA verifies behavior |
| Audio | `audio` | Sound, music, audible feedback or synchronization changes | Art/UX and Engineering for audiovisual timing; independent audio peer review |
| Narrative | `narrative` | Story, dialogue, world text or localization-sensitive content | Game Design and Art/UX; independent narrative peer review |
| QA | `qa` | Functional, regression, accessibility and integrated acceptance criteria, including documented gameplay cases | Verify the handed-off artifact against approved criteria; request GD through assigning controller for unclear gameplay, pausing dependent checks; final reviewer must not author the assessed work or invent post-hoc criteria |
| Release | `release` | Packaging, distribution, deployment, platform compliance or support handoff | Engineering, QA and owner for public release; independent release verification |

## Assign deliverables and parallel work

For Implement intake, PM splits the spec into assessable tickets. Record the following on each ticket.

- `Blocked by` with the prerequisite issue IDs or `None`.
- One accountable role, the files/assets, input/output contract, acceptance criteria and integration owner.
- The required roles in handoff order, including independent reviewers. For each role name the output or verdict its successor needs.
