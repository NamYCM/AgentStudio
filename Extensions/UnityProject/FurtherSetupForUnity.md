# Further Setup for Unity

## 1. Select project and confirm consent

- Step 1: Resolve studio/document roots from Setup. Detect Unity by `ProjectSettings/ProjectVersion.txt`, `Assets/` and `Packages/manifest.json` at the project root.

  **If:** Unity markers absent
  - Step 1: Search nested folders excluding generated/cache directories.

  **If:** Several projects match
  - Step 1: Ask which project.

- Step 2: Before installation, present the full setup: Unity CLI (Editor/modules and project opening), Unity Test Framework (Engineering unit tests), and uloop CLI, project package and agent skills (gameplay automation).

  **If:** Consent missing
  - Step 1: Ask for consent.

  **If:** Declined
  - Step 1: Stop.

- Step 3: Inspect Unity version and packages after consent.

## 2. Install and verify missing components

Reuse installed components and compatible versions. Mark verified components available; record failures/incompatibilities and continue independent steps. Leave Editor upgrades to the user.

| Component | Procedure | Verification |
|---|---|---|
| Unity CLI | Check `unity --version` and installation locations; resolve PATH if installed, otherwise follow [standalone CLI instructions](https://docs.unity.com/en-us/unity-cli/use-unity-cli). | `unity --version` and `unity --help` |
| Test Framework | Retain compatible `com.unity.test-framework`; if missing, install an Editor-compatible version through Package Manager using [instructions](https://docs.unity3d.com/Packages/com.unity.test-framework@1.1/manual/index.html). | Package resolution and Test Runner availability |
| uloop | Unity older than 2022.3: recommend upgrade and skip installation. Otherwise follow [uloop instructions](https://github.com/hatayama/unity-cli-loop) and the sequence below. | Editor connection through `uloop list` |

**If:** Supported Unity version

- Step 1: Check `uloop -v` and installation locations.

  **If:** Host CLI absent
  - Step 1: Install it.
- Step 2: Check project package compatibility.

  **If:** Package absent
  - Step 1: Run `uloop package install` from the selected project.
- Step 3: Reuse agent skills or install missing ones with the documented host option (`uloop skills install --agents` for Codex).
- Step 4: Open the project and verify connection.

## 3. Synchronize local roles

- Step 1: Create `<document-root>/LocalRoles/UnityProject/`. Copy bundled `UnityEngineer.md` and `UnityQA.md` over missing/different local copies; retain identical copies.
- Step 2: Create missing `LocalRoles/Engineering.md` and `QA.md`, preserving existing content. Add missing relative links requiring each role to follow its corresponding `UnityProject/` guide for the selected project.
- Step 3: Verify copied contents and links. Use [SaveSetup](../../Tools/SaveSetup.md) to save `unitySetup` with projectPath, projectVersion, consentReference, components, roleSynchronization, blockers and status. Do not edit Setup.json directly.

**If:** All Unity steps verify
- Step 1: Mark Unity setup complete.

**Else:**
- Step 1: Mark Unity setup incomplete.

Keep core setup status separate and activate available roles with explicit capability limits. On rerun, check every step and complete only missing installations/references or outdated copies.
