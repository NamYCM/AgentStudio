# Task branch lookup

Inspect local branches and remote-tracking branches in the deliverable repository. Refresh remote references when a remote is configured. Compare the branch name after removing its remote qualifier. Match the exact Task ID or the Task ID followed by a hyphen, so `TASK-12` matches `TASK-12-hud` and excludes `TASK-120-hud`.

Count local and upstream copies of the same branch once. For a remote-only match, use its existing name and set up a local tracking branch when checking it out. If multiple distinct branches match, or the upstream is ambiguous, give the candidates to the Orchestrator to identify the canonical branch before committing or merging.
