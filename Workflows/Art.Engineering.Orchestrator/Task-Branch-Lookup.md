# Task branch lookup

- Step 1: Inspect local branches and remote-tracking branches in the deliverable repository.

  **If:** A remote is configured
  - Step 1: Refresh remote references.

- Step 2: Compare the branch name after removing its remote qualifier. Match the exact Task ID or the Task ID followed by a hyphen, so `TASK-12` matches `TASK-12-hud` and excludes `TASK-120-hud`. Count local and upstream copies of the same branch once.
- Step 3: Handle the matches.

  **If:** Multiple distinct branches match, or the upstream is ambiguous
  - Step 1: Give the candidates to the Orchestrator to identify the canonical branch before committing or merging.

  **Else if:** Remote-only match
  - Step 1: Use its existing name and set up a local tracking branch when checking it out.
