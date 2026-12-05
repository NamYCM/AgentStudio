# Skills setup

Repair only the requested missing or incomplete skill fields. Do not reinstall or refresh already verified skills during an ordinary readiness repair; manual full Setup may check for updates.

- Step 1: Follow current installation instructions at [mattpocock/skills](https://github.com/mattpocock/skills). Discover host-supported installation methods and paths.
- Step 2: Install **all skills**, including shared dependencies and `setup-matt-pocock-skills`. Reuse existing installations; avoid duplicate methods and preserve user customizations.
- Step 3: Run `setup-matt-pocock-skills` to configure tracker, triage labels and domain documents. Reuse confirmed choices; preserve its required questions and draft confirmation.
- Step 4: Apply project destination rules over upstream defaults. Generated configuration, specs, tickets, glossary and ADRs use the resolved document root unless explicitly authorized elsewhere. Update agent-instruction files only where project rules permit; record actual paths for consumers.
- Step 5: Verify skills are readable/discoverable and configuration is complete.

  **If:** Activation requires a new session
  - Record the blocker and keep setup incomplete.
- Step 6: Explicit manual Setup reruns check/refresh installation and configuration. Ordinary commands neither check skill versions nor reinstall/update skills.

  **If:** Required skill becomes unavailable during use
  - Block affected work and request manual Setup.
- Step 7: Use [SaveSetup](../Tools/SaveSetup.md) with section skills and the actual installation and configuration evidence. Supply unresolved blockers, or an empty blockers array after verification.
