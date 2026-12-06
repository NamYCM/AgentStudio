# Skills setup

## Required skills

- `setup-matt-pocock-skills`
- `grill-with-docs`
- `grilling`
- `domain-modeling`
- `to-spec`
- `to-tickets`

## Execute

- Step 1: Identify the host and existing installation scope. Reuse readable required skills. Install only missing required skills from [mattpocock/skills](https://github.com/mattpocock/skills), including their bundled files, using selective installation. For manual Setup, check/refresh only this set. Do not uninstall other installed skills.

  Use the host-supported selective installer or `npx skills@latest add mattpocock/skills --skill <missing-skill-names> -a <actual-agent>` with actual names and scope. Do not install the full plugin or use an unfiltered update.

- Step 2: If project skill configuration is missing or incomplete, run `setup-matt-pocock-skills` for tracker and domain docs. Reuse confirmed choices and its required confirmations. Preserve or configure the ready-for-agent label mapping used by to-spec and to-tickets even if upstream skips triage configuration. Use the resolved document root for configuration, specs, tickets, glossary and ADRs unless explicitly authorized elsewhere. Update agent-instruction files only where project rules permit.
- Step 3: Verify the required skills are discoverable/readable and configuration is complete.

  **If:** Activation requires a new session
  - Record the blocker and keep setup incomplete.

- Step 4: Use [SaveSetup](../Tools/SaveSetup.md) with section skills, actual installation/configuration evidence and allSkillsVerified true only when the required set is verified. Supply unresolved blockers or an empty blockers array after verification.

**If:** A required skill becomes unavailable during use
- Block affected work and request manual Setup.
