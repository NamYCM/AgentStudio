# AgentStudio

**Turn your AI coding agent into a coordinated software and game development team.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](Setup/Python.md)
[![Codex](https://img.shields.io/badge/Codex-Native%20subagents-222222)](Extensions/Codex/ActiveWakeOnAgentMessages.md)
[![Unity](https://img.shields.io/badge/Unity-Optional%20extension-222222?logo=unity)](Extensions/UnityProject/FurtherSetupForUnity.md)
[![Workflow tests](https://github.com/NamYCM/AgentStudio/actions/workflows/python-workflow-tests.yml/badge.svg?branch=develop)](https://github.com/NamYCM/AgentStudio/actions/workflows/python-workflow-tests.yml)
[![GitHub stars](https://img.shields.io/github/stars/NamYCM/AgentStudio?style=flat)](https://github.com/NamYCM/AgentStudio/stargazers)

[Why AgentStudio](#why-agentstudio) · [How it works](#how-it-works) · [Quick start](#quick-start) · [Commands](#commands) · [Architecture](#architecture) · [Roadmap](#roadmap)

Give AgentStudio a feature request. A Project Manager clarifies what you want, breaks it into tickets and assigns the right specialists. An Orchestrator coordinates their work, respects dependencies, routes questions, and collects results and independent reviews.

You make the product decisions. Your agents handle the work. A lightweight Python engine controls the workflow.

**Designed for all AI coding agents, with Codex as the current focus.** AgentStudio aims to be provider-independent; today, execution requires a compatible host with native subagent controls. Cross-provider agent invocation is on the roadmap.

> **Let AI decide what to build and how to build it. Let code decide what happens next.**

**Agent invocation rule:** Execute Studio procedures only when the user explicitly asks to follow a command or a specific procedure. A command tag supplied as an instruction qualifies; mentioning, reading, reviewing or editing Studio files alone does not. Otherwise perform the requested work directly without activating Studio production, role assignment, delegation or Setup.

## Why AgentStudio?

Managing several AI agents is easy to demonstrate and hard to keep reliable across a real project. Prompt-only coordination can lose track of dependencies, repeat context, mix responsibilities, or declare work finished before it has been verified.

AgentStudio separates creative and technical reasoning from workflow control.

| Challenge | AgentStudio's approach |
| --- | --- |
| Unclear requirements | A dedicated PM researches the project, clarifies intent with you, and creates an approved specification and ticket plan. |
| Unpredictable orchestration | A Python engine selects the next action from recorded workflow state and observed host capabilities. |
| Expensive context | The Orchestrator delegates rather than reading implementation context; workers receive focused assignments. Optional pre-caching prepares reusable orchestration context. |
| Conflicting or blocked work | Explicit ticket dependencies, ordered assignments and available worker slots govern dispatch. Independent work can continue when another path is blocked. |
| Weak verification | Independent QA, acceptance criteria, review evidence and bounded revision handling keep verification separate from implementation. |
| Lost progress | Persistent request, ticket, assignment, message and checkpoint records support status checks, recovery and resumption. |
| Constant polling | On supported hosts, agent-completion events can wake the Orchestrator after it ends its turn. |
| Rigid agent roles | Reusable role definitions, project-local worker overrides, and configurable model/reasoning tiers let you adapt the team. |

The workflow engine uses only the Python standard library. It relies on your existing AI host for agent execution and communication rather than adding another model API or agent runtime.

## How it works

```mermaid
flowchart TD
    U["You: feature request"] --> O["Orchestrator"]
    O --> P["Project Manager"]
    P <-->|"Clarify and approve scope via Orchestrator"| U
    P --> T["Approved spec + dependency-aware tickets"]
    T --> E["Python workflow engine"]
    E -->|"Next action"| O
    O --> D["Design / Art / Audio / Narrative"]
    O --> C["Engineering"]
    D --> R["Results + evidence"]
    C --> R
    R --> E
    O --> Q["Independent QA when required"]
    Q -->|"Verdict + evidence"| E
    E -->|"Revision or next eligible work"| O
    E -->|"Completed workflow"| F["Final report"]
    F --> U
```

This is a conceptual overview, not a fixed pipeline: the PM selects the roles and assignment order needed for each request. The engine dispatches eligible work according to dependencies and actual host capacity.

**Example:** Ask AgentStudio to add a new combat mechanic to a game. The PM clarifies its rules and acceptance criteria, Game Design can settle gameplay behavior, Engineering implements the approved design, and QA independently checks the result. If review fails, the workflow can schedule a revision; if a decision is missing, the affected work pauses and the question is routed back to you.

### Meet your team

| Role | Responsibility |
| --- | --- |
| [Orchestrator](Roles/Orchestrator.md) | Coordinates agents, routes messages, handles workflow actions and delivery. Does not implement the feature. |
| [Project Manager](Roles/Project-Manager.md) | Clarifies requirements, plans tickets, chooses roles and manages scope changes. |
| [Game Design](Roles/Game-Design.md) | Defines game rules, mechanics and player-facing behavior. |
| [Engineering](Roles/Engineering.md) | Designs, implements and verifies technical changes. |
| [Art](Roles/Art.md), [Audio](Roles/Audio.md), [Narrative](Roles/Narrative.md) | Produce discipline-specific creative deliverables. |
| [QA](Roles/QA.md) | Independently verifies deliverables against approved criteria. |
| [Production](Roles/Production.md), [Release](Roles/Release.md) | Support production coordination and release-related assignments. |

## Quick start

### 1. Get AgentStudio

```bash
git clone --branch develop https://github.com/NamYCM/AgentStudio.git
```

Copy the complete AgentStudio package into or alongside your project workspace (without the cloned repository's `.git` directory). Keep its folders and relative links intact. Open your project in an AI coding host that supports the required native subagent controls.

### 2. Set up your project

Ask your coding agent to follow [Setup.md](Setup.md). For example, if the package is at `AgentStudio/` inside your project:

```text
Follow AgentStudio/Setup.md and configure AgentStudio for this project.
```

Requirements: Python 3.10+, a compatible agent host, and the required [skills](Setup/Skills.md). Setup checks dispatch controls, configures worker model/reasoning tiers and project documentation, and offers optional Unity support. Git is supported but not required for the core workflow. Codex has a dedicated [event-wake configuration](Extensions/Codex/ActiveWakeOnAgentMessages.md).

### 3. Give the team its first task

```text
Follow AgentStudio/Commands/studio-implement-task.md.

Add a daily quest system with three rotating objectives,
progress tracking, and claimable rewards.
```

Replace the example with any feature, bug fix or project change. The PM handles clarification before the team proceeds with approved work.

To inspect progress or recover interrupted work, use the Status or Resume command below.

## Commands

| Command | Use when |
| --- | --- |
| [Implement](Commands/studio-implement-task.md) | Start work on a new request or a change to existing work. |
| [Resume](Commands/studio-resume-task.md) | Continue an identified task from its recorded stage. |
| [Status](Commands/studio-check-status.md) | Request a snapshot of task status and evidence. |
| [Pre-cache Orchestrator](Commands/pre-cache-orchestrator-implement-task.md) | Prepare the initial reusable orchestration context without starting work. |
| [Update global role](Commands/studio-update-global-role.md) | Add or revise a reusable Studio role. |
| [Update local role](Commands/studio-update-local-role.md) | Amend an existing worker role for one project. |
| [Maintain Studio](Commands/update-studio-workflow.md) | Change the reusable workflow package. |
| [Update pre-cache list](Commands/check-and-update-pre-cache-orchestrator.md) | Maintain the initial Orchestrator document list. |
| [Relocate tools](Commands/relocate-tools.md) | Preview and relocate tool/guide pairs by role usage; standalone. |
| [Relocate workflow documents](Commands/relocate-workflow-documents.md) | Consolidate and relocate workflow documents by usage; runs directly without Setup or production routing. |

## Architecture

```text
AgentStudio/
├── Commands/      User-facing entry points
├── Roles/         Specialist responsibilities and boundaries
├── Workflows/     Reusable role-specific procedures
├── Tools/
│   ├── Core/      Python workflow engine and persistent state
│   ├── ActionGuide/  Procedures selected by the engine
│   └── ...        Role-scoped tools and verification
├── Setup/         Project, host, Python and skills configuration
├── Extensions/    Codex and Unity-specific integration
└── Templates/     Structured project deliverables
```

### Code-controlled coordination

The [workflow engine](Tools/Core/workflow_engine.py) selects what should happen next: dispatch eligible assignments, route events, wait or yield, reconcile state, schedule revisions, merge when applicable, or finish the request. The host still performs native agent spawning, messaging and waiting.

Agents execute the returned NextAction string (nonzero exit means failure); a generic completion resumes the invoking guide. Machine-readable utility contracts retain their structured results. Follow tool guides instead of reading source. Python-selected procedures live under `Tools/ActionGuide/<RoleName>/`; the runtime and relocation scanner share `Tools/Core/action_guides.py`.

### Persistent project knowledge

Reusable Studio files stay separate from generated project documents. By default, operational records and project documents live in `<project-root>/AgentWorkspace/`, or in your configured [document root](Tools/CommonParameters/DocumentRoot.md). The [JSON record layout](Tools/WorkflowRecords.md) preserves assignments, ticket dependencies, review state, message history, checkpoints and lock information. Git projects can also track document snapshots separately.

### Built to use focused context

The Orchestrator is a controller, not an engineer or designer. It reads coordination guides rather than delegated role or implementation documents. Workers receive their own assignment and relevant context. Configurable model/reasoning tiers and optional initial document pre-caching provide further control over context and compute; actual savings depend on the host, model and task.

## Optional Unity extension

AgentStudio is not limited to Unity, but includes dedicated [Unity setup](Extensions/UnityProject/FurtherSetupForUnity.md), [engineering](Extensions/UnityProject/UnityEngineer.md) and [QA](Extensions/UnityProject/UnityQA.md) guides.

For features, the Unity engineering workflow freezes the code contract before handing it to separate test and implementation authors. A coordinator integrates their outputs, verifies the tests, and hands the result to independent QA. This is designed to reduce implementation bias and improve regression coverage.

## Roadmap

- [x] **Convert all predictable workflow actions into code logic.** Move deterministic orchestration decisions into the Python workflow engine, leaving reasoning and creative work to AI agents.
- [ ] **Worktree subscription management.** Build a tool that assigns and manages a separate Git worktree for each task, allowing tasks to run in isolated workspaces without interfering with one another.
- [ ] **Cross-provider agent invocation.** Build a tool to invoke agents from other AI providers, allowing a single workflow to delegate work across different agent ecosystems.

The long-term goal is a provider-independent workflow where the best-suited agent can handle each assignment without changing the orchestration logic.

## Verification and current status

AgentStudio is under active development. The Python engine has automated tests; live orchestration additionally depends on the configured host's native controls and capabilities. See the [verification guide](Tools/WorkflowEngineTests.md) for unit tests and live integration checks.

Run from the Studio root:

```bash
python -B -m unittest discover -s Tools/Tests -p "test_*.py" -v
python -B -m unittest discover -s Tools/Orchestration -p "test_*.py" -v
```

AgentStudio integrates selected skills from [Matt Pocock's skills collection](https://github.com/mattpocock/skills) and incorporates [Karpathy-inspired coding guidelines](Design/References/Karpathy-Guidelines.md).

## Help shape AgentStudio

If you want AI agents to work more like a real development team — with clear responsibilities, predictable coordination and verifiable results — [star the repository](https://github.com/NamYCM/AgentStudio) and share it with another developer.

Have a workflow problem, feature idea or reproducible bug? [Open an issue](https://github.com/NamYCM/AgentStudio/issues).
