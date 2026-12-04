# Role lookup

- Step 1: Match the assigned name or stable ID. PM denotes Project Manager, GD denotes Game Design, and Art/UX denotes Art. For a specialization or discipline reviewer use the assigned parent role.

- Step 2: Resolve the filename under `<studio-root>/Roles/`.

  **If:** Role marked **Eligible**
  - Step 1: Resolve the optional project source using the same filename under `<document-root>/LocalRoles/`.

Must follow: Don't read role file rule when you just want to know its path to tell sub agent to follow.

| Role name | Stable ID | Filename | Local supplement | Pre-dispatch tier exception |
|---|---|---|---|---|
| Orchestrator | `studio.orchestrator` | `Orchestrator.md` | Global only | — |
| Project Manager | `production.project-manager` | `Project-Manager.md` | Global only | — |
| Production | `production.producer` | `Production.md` | Eligible | — |
| Game Design | `design.game-design` | `Game-Design.md` | Eligible | — |
| Art | `art` | `Art.md` | Eligible | — |
| Engineering | `engineering` | `Engineering.md` | Eligible | — |
| Audio | `audio` | `Audio.md` | Eligible | — |
| Narrative | `narrative` | `Narrative.md` | Eligible | — |
| QA | `qa` | `QA.md` | Eligible | — |
| Release | `release` | `Release.md` | Eligible | — |
