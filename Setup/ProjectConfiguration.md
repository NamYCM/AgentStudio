# Project configuration

For existing setup, repair only the requested roots, consent or project blockers. Do not repeat Git initialization or unrelated setup.

- Step 1: Resolve studio root as the parent directory of Setup/, project root from the workspace/request, and document root using [DocumentRoot](../Tools/CommonParameters/DocumentRoot.md).
- Step 2: Check for an existing setup record.

  **If:** `<document-root>/Studio/Setup.json` exists
  - Read it; preserve approved choices and unrelated records. Resolve incompatible values before replacement.
- Step 3: Check for the Git repository containing the project.

  **If:** Initial project configuration and no Git repository
  - Ask whether to use Git. Preserve a previously recorded or confirmed decision; do not repeat this during targeted repairs.

    **If:** Approved
    - Step 1: Initialize Git at the project root and stage the existing project files with normal ignore rules.
    - Step 2: Create and verify a commit with the exact message `Initial commit` before any Setup writes or installs. Use an empty baseline if there are no eligible files.

    **Else if:** Declined
    - Continue Setup without Git operations.
- Step 4: Check Git project changes before writing.

  **If:** Git project
  - Inspect staged, unstaged and untracked changes before Setup writes. Record which changes Setup owns so a retry can finish without including unrelated work.
- Step 5: Use [SaveSetup](../Tools/SaveSetup.md) with section project and actual projectRoot and consentReference. Supply any unresolved project blockers, or an empty blockers array after verification.
