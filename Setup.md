# Set up AgentStudio

Run on explicit request or when an invoked Studio command needs initial setup. Setup invocation authorizes required configuration, skill installation and the final Setup commit in an existing project repository. Ask before initializing the main project repository. Setup authorizes local document tracking for Git projects. Reading or editing this guide does not run Setup.

## 1. Configure core setup

- Step 1: Follow [Python prerequisite](Setup/Python.md).
- Step 2: Follow [Project configuration](Setup/ProjectConfiguration.md).
- Step 3: Follow [Host configuration](Setup/HostConfiguration.md).

  **If:** Actual host is Codex
  - Follow [Codex event-driven setup](Extensions/Codex/README.md#setup-only-activation). Respect the explicit permission and restart/probe boundaries; resume only the affected stage when pending.

- Step 4: Follow [Skills setup](Setup/Skills.md).
- Step 5: Independently verify roots, inventory, README and command procedure links, runtime, mappings, controls and skill configuration.

  **If:** Core setup is incomplete according to SaveSetup or actual verification
  - Follow [GetSetupGuideIfNecessary](Tools/GetSetupGuideIfNecessary.md) for only the remaining work. Return after that procedure; do not repeat finalization.

  **Else:**
  - Continue to Section 2.

## 2. Check for Unity setup

- Step 1: Check whether Unity setup applies.

  **If:** Unity project
  - Step 1: Read [Further Setup for Unity](Extensions/UnityProject/FurtherSetupForUnity.md).
  - Step 2: Summarize the additional installs and ask for any missing consent.

    **If:** Approved
    - Run and verify it.
- Step 2: Continue to finalization when Unity setup completes, is skipped, or does not apply. Carry forward any blockers from an approved Unity setup.

## 3. Finalize project setup

- Step 1: Check finalization eligibility.

  **If:** Git project and core setup and any approved Unity setup pass verification
  - Continue to Step 2 of this section.

  **Else:**
  - Retain the setup changes, record any blockers, and continue to the final section.
- Step 2: Add one anchored, literal directory rule to the project root `.gitignore` for a resolved document root inside the project, such as `/AgentWorkspace/`. Reuse the rule if present and verify it with `git check-ignore -v --no-index` on the setup record. An external document root needs no rule. If files under the document root are already tracked, report them and preserve their index entries.
- Step 3: Select the ignore rule and shared project configuration changes made by Setup, such as Unity package changes and project tooling files needed by another checkout. Keep the document root, machine-local files, and unrelated changes out of the commit. Verify the exact proposed commit contents.

  **If:** No eligible changes remain
  - Continue to the final section.

  **Else if:** Eligible changes cannot be isolated
  - Report the blocker and preserve existing staged work.
- Step 4: Commit with the exact message `Setup agent studio`. Verify its message and paths.

## 4. Document tracking setup

- Step 1: Check document tracking eligibility.

  **If:** Successful Git project finalization (including when no project commit was needed)
  - Step 1: Use the resolved document root. Verify it is distinct from the project root and does not contain the project. Run `git init` there unless it already has its own repository. On failure, report the blocker.
  - Step 2: From the verified main project worktree, run the snapshot tool using the [Document Snapshot guide](Tools/DocumentSnapshot.md). Use the Setup commit or current HEAD when Setup had no eligible changes. Record the snapshot result or error.

  **Else if:** Non-Git project
  - Record document tracking as not applicable.

  **Else:**
  - Preserve finalization blockers.

- Step 2: After all applicable setup finalization steps verify (including a documented skip where not applicable), use [SaveSetup](Tools/SaveSetup.md) with section finalization, verified: true and the actual evidence. Do not record completion while an applicable finalization step is blocked.
- Step 3: Report the project commit ID or why no commit was made, snapshot outcome, setup record path and revision, retained choices and blockers. Setup never resumes paused work.
