# Set up AgentStudio

Run on explicit request or when an invoked Studio command needs initial setup. Setup invocation authorizes required configuration, skill installation and the final Setup commit in an existing project repository. Ask before initializing the main project repository. Setup authorizes local document tracking for Git projects. Reading or editing this guide does not run Setup.

## 1. Resolve configuration

- Step 1: Resolve studio root from this file, project root from the workspace/request, and document root using [DocumentRoot](Tools/CommonParameters/DocumentRoot.md).
- Step 2: Check for an existing setup record.

  **If:** `<document-root>/Studio/Setup.json` exists
  - Step 1: Read it; preserve approved choices and unrelated records. Resolve incompatible values before replacement.
- Step 3: Check for the Git repository containing the project.

  **If:** No Git repository
  - Step 1: Ask whether to use Git.

    **If:** Approved
    - Step 1: Initialize Git at the project root and stage the existing project files with normal ignore rules.
    - Step 2: Create and verify a commit with the exact message `Initial commit` before any Setup writes or installs. Use an empty baseline if there are no eligible files.

    **Else if:** Declined
    - Step 1: Continue Setup without Git operations.
- Step 4: Check Git project changes before writing.

  **If:** Git project
  - Step 1: Inspect staged, unstaged and untracked changes before Setup writes. Record which changes Setup owns so a retry can finish without including unrelated work.
- Step 5: Verify a usable Python 3.10+ interpreter for all Studio hosts (for example, `python --version` or `python3 --version`).

  **If:** Compatible interpreter is installed
  - Step 1: Reuse it.

  **Else:**
  - Step 1: Install a supported Python version with Setup authorization and verify the executable used for Studio tools.

  The tools use the standard library.

  **If:** Python is unavailable
  - Step 1: Report the blocker; do not run Python tools or claim Setup complete.

  **Else:**
  - Step 1: Use [SaveSetup](Tools/SaveSetup.md) for every Setup.json creation/update after Python is available; never hand-edit it. Save partial status incomplete if a stage stops before verification. Verify README, workflow, all command files under `Commands/` and bundled links.
- Step 6: Inspect actual host dispatch controls. Retain supported High/Medium/Low model + reasoning-effort mappings; ask only for missing or unsupported choices. Medium is the worker default. Keep the current Orchestrator model unchanged.
- Step 7: Handle dispatch capability.

  **If:** Required controls unavailable
  - Step 1: Leave setup incomplete and request a supported substitute.
  - Step 2: Perform bootstrap configuration directly until dispatch is available.

  **If:** Dispatch available
  - Step 1: [Use configured workers](Workflows/Orchestrator/spawn_sub_agent.md) and independent verification.

## 1a. Optional Codex event-driven waiting

**If:** Actual host is Codex
- Step 1: Automatically follow [Codex event-driven setup](Extensions/Codex/README.md#setup-only-activation). Explain purpose and obtain explicit owner permission before enabling the experimental flag or running the wake probe.
- Step 2: Record choice, scope, restart/probe state and evidence.

  **If:** Pending
  - Step 1: Stop at the documented boundary; resume Setup after restart or native probe notifications.

  **Else if:** Declined or unavailable
  - Step 1: Retain bounded native waits.

**Else:**
- Step 1: Skip this stage.

For a one-time migration of an otherwise valid record, run only this affected stage, not unrelated Git/bootstrap/skill installation; preserve prior setup verification and update the record. When initial Setup is incomplete, resume remaining stages after this stage resolves.

## 2. Install and configure skills

- Step 1: Follow current installation instructions at [mattpocock/skills](https://github.com/mattpocock/skills). Discover host-supported installation methods and paths.
- Step 2: Install **all skills**, including shared dependencies and `setup-matt-pocock-skills`. Reuse existing installations; avoid duplicate methods and preserve user customizations.
- Step 3: Run `setup-matt-pocock-skills` to configure tracker, triage labels and domain documents. Reuse confirmed choices; preserve its required questions and draft confirmation.
- Step 4: Apply project destination rules over upstream defaults. Generated configuration, specs, tickets, glossary and ADRs use the resolved document root unless explicitly authorized elsewhere. Update agent-instruction files only where project rules permit; record actual paths for consumers.
- Step 5: Verify skills are readable/discoverable and configuration is complete.

  **If:** Activation requires a new session
  - Step 1: Record the blocker and keep setup incomplete.
- Step 6: Explicit manual Setup reruns check/refresh installation and configuration. Ordinary commands neither check skill versions nor reinstall/update skills.

  **If:** Required skill becomes unavailable during use
  - Step 1: Block affected work and request manual Setup.

## 3. Save and verify

- Step 1: Supply the following actual values through [SaveSetup](Tools/SaveSetup.md), using its field names and validation contract. For an existing record, supply only changed fields:
  - `schemaVersion: 1`, `policyVersion: "agent-tiers-skills-v2"`, unique `revision`, actual `verifiedAtUtc`, authorization in `consentReference`.
  - Resolved `projectRoot`, `studioRoot`, `documentRoot`.
  - Exactly `High`, `Medium`, `Low` in `tiers`, each with approved `model` and `reasoningEffort`.
  - `hostCapabilities`: host, supportedControls and evidence, including actual Python interpreter and version verification.
  - For Codex only, `codexEventWake`: consent, mode, state, actual host version/config scope and verification evidence or blocker under the [Codex extension](Extensions/Codex/README.md). Preserve existing choice unless explicitly revisited or known host controls change.
  - `skillSetup`: repository, installationMethod, installationLocation, installedRevision if exposed, allSkillsVerified, configurationPaths and setupSkillOutcome.
  - `status: "complete"` only after verification; otherwise `"incomplete"` with blockers.
- Step 2: Independently verify roots, inventory, Python runtime, mappings, controls and skill configuration. Preserve historical installation metadata; old Studio forwarders do not satisfy the new skill dependency.
Existing records without `skillSetup` need one initial migration. Later commands validate core configuration without rechecking installed skills. Root, command or host-control changes refresh only affected configuration; skill maintenance requires explicit Setup.

## 4. Check for Unity setup

- Step 1: Check whether Unity setup applies.

  **If:** Unity project
  - Step 1: Read [Further Setup for Unity](Extensions/UnityProject/FurtherSetupForUnity.md).
  - Step 2: Summarize the additional installs and ask for any missing consent.

    **If:** Approved
    - Step 1: Run and verify it.
- Step 2: Continue to finalization when Unity setup completes, is skipped, or does not apply. Carry forward any blockers from an approved Unity setup.

## 5. Finalize project setup

- Step 1: Check finalization eligibility.

  **If:** Git project and core setup and any approved Unity setup pass verification
  - Step 1: Continue to Step 2 of this section.

  **Else:**
  - Step 1: Retain the setup changes, record any blockers, and continue to the final section.
- Step 2: Add one anchored, literal directory rule to the project root `.gitignore` for a resolved document root inside the project, such as `/AgentWorkspace/`. Reuse the rule if present and verify it with `git check-ignore -v --no-index` on the setup record. An external document root needs no rule. If files under the document root are already tracked, report them and preserve their index entries.
- Step 3: Select the ignore rule and shared project configuration changes made by Setup, such as Unity package changes and project tooling files needed by another checkout. Keep the document root, machine-local files, and unrelated changes out of the commit. Verify the exact proposed commit contents.

  **If:** No eligible changes remain
  - Step 1: Continue to the final section.

  **Else if:** Eligible changes cannot be isolated
  - Step 1: Report the blocker and preserve existing staged work.
- Step 4: Commit with the exact message `Setup agent studio`. Verify its message and paths.

## 6. Document tracking setup

- Step 1: After successful Git project finalization (including when no project commit was needed), use the resolved document root. Verify it is distinct from the project root and does not contain the project. Run `git init` there unless it already has its own repository. On failure, report the blocker.
- Step 2: From the verified main project worktree, run the snapshot tool using the [Document Snapshot guide](Tools/DocumentSnapshot.md). Use the Setup commit or current HEAD when Setup had no eligible changes. Record the snapshot result or error.
- Step 3: Report the project commit ID or why no commit was made, snapshot outcome, setup record path and revision, retained choices and blockers. Setup never resumes paused work.
