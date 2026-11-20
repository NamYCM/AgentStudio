# Set up AgentStudio

Run on explicit request or when an invoked Studio command needs initial setup. Command invocation authorizes required setup and skill installation; reading/editing this file does not execute it.

## 1. Resolve configuration

1. Resolve studio root from this file, project root from the workspace/request, and document root using [Records](Workflows/Records.md).
2. Read `<document-root>/Studio/Setup.json`. Preserve approved choices and unrelated records; resolve incompatible values before replacement.
3. Verify README, workflow, all six command files and bundled links.
4. Inspect actual host dispatch controls. Retain supported High/Medium/Low model + reasoning-effort mappings; ask only for missing or unsupported choices. Medium is the worker default. Keep the current Orchestrator model unchanged.
5. If required controls are unavailable, leave setup incomplete and request a supported substitute. Perform bootstrap configuration directly until dispatch is available; then use configured workers and independent verification.

## 2. Install and configure skills

1. Follow current installation instructions at [mattpocock/skills](https://github.com/mattpocock/skills). Discover host-supported installation methods and paths.
2. Install **all skills**, including shared dependencies and `setup-matt-pocock-skills`. Reuse existing installations; avoid duplicate methods and preserve user customizations.
3. Run `setup-matt-pocock-skills` to configure tracker, triage labels and domain documents. Reuse confirmed choices; preserve its required questions and draft confirmation.
4. Apply project destination rules over upstream defaults. Generated configuration, specs, tickets, glossary and ADRs use the resolved document root unless explicitly authorized elsewhere. Update agent-instruction files only where project rules permit; record actual paths for consumers.
5. Verify skills are readable/discoverable and configuration is complete. If activation requires a new session, record the blocker and keep setup incomplete.
6. Explicit manual Setup reruns check/refresh installation and configuration. Ordinary commands neither check skill versions nor reinstall/update skills. If a required skill becomes unavailable during use, block affected work and request manual Setup.

## 3. Save and verify

1. Save `<document-root>/Studio/Setup.json` with:
   - `schemaVersion: 1`, `policyVersion: "agent-tiers-skills-v2"`, unique `revision`, actual `verifiedAtUtc`, authorization in `consentReference`.
   - Resolved `projectRoot`, `studioRoot`, `documentRoot`.
   - Exactly `High`, `Medium`, `Low` in `tiers`, each with approved `model` and `reasoningEffort`.
   - `hostCapabilities`: host, supported controls and verification evidence.
   - `skillSetup`: repository, installation method/location, installed revision if exposed, all-skills verification, configuration paths and setup-skill outcome.
   - `status: "complete"` only after verification; otherwise `"incomplete"` with blockers.
2. Independently verify roots, inventory, mappings, controls and skill configuration. Preserve historical installation metadata; old Studio forwarders do not satisfy the new skill dependency.
3. Report record path/revision, retained choices and blockers. Setup never resumes paused work.

Existing records without `skillSetup` need one initial migration. Later commands validate core configuration without rechecking installed skills. Root, command or host-control changes refresh only affected configuration; skill maintenance requires explicit Setup.

## 4. Check for Unity setup

1. Check whether the current project is a Unity project. IF not, finish; ELSE read [Further Setup for Unity](Extensions/UnityProject/FurtherSetupForUnity.md).
2. Summarize its additional installs and their purposes, then ask whether to run it. IF accepted, run it; ELSE skip it.

