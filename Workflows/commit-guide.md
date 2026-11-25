# Engineer and Artist session commits

At session end, commit the changes you own in the repository containing the deliverable. Take turns with other workers on the same task branch so each commit contains one agent's work. A session with no changes needs no commit.

1. Read the **Task ID** from the Studio brief. Engineer and Artist sessions for every PM ticket under that brief share the same task branch.
2. Find the branch using [task branch lookup](#task-branch-lookup). Check out the existing match. If it is already checked out in another worktree, coordinate with its worker and commit there. If there is no match, create and check out `<task-id>-<short-title>` from the session's working base. Use a short hyphenated title. Recheck the branch list under exclusive access before creating it.
3. Follow [local changes and updates](#local-changes-and-updates) for any checkout or pull. On the task branch, stage your session's files or hunks and inspect the entire staged diff. Commit when the diff contains exactly your intended changes.
4. Write the subject and body as separate paragraphs using the format below. Verify the branch, commit contents and message with `git log -1 --stat`, then keep exclusive use of this worktree through the document snapshot.
5. From the worktree containing the verified project commit, run the [document snapshot script](../Tools/document_snapshot.py) with `python "<studio-root>/Tools/document_snapshot.py" "<document-root>"`. Supply the [resolved document root](Records.md) initialized by Setup. Include the branch, project commit ID and snapshot outcome in your handoff. Report snapshot failures with the successful project commit ID.

```text
<type>: <short summary>

<AgentModelName> <role-name>: <brief description of the work>
```

Choose one type from `fix`, `feature`, `chore`, `refactor`, `resolve-conflict` or `asset`. Use `asset` when the main change creates or updates assets, including VFX. Use the role name from the assignment in the body. Use the observed model name when available, otherwise the configured model name.

## Task branch lookup

Inspect local branches and remote-tracking branches in the deliverable repository. Refresh remote references when a remote is configured. Compare the branch name after removing its remote qualifier. Match the exact Task ID or the Task ID followed by a hyphen, so `TASK-12` matches `TASK-12-hud` and excludes `TASK-120-hud`.

Count local and upstream copies of the same branch once. For a remote-only match, use its existing name and set up a local tracking branch when checking it out. If multiple distinct branches match, or the upstream is ambiguous, give the candidates to the Orchestrator to identify the canonical branch before committing or merging.

## Local changes and updates

Use rebase for routine synchronization. On a tracking branch, pull with `git pull --rebase`. The Orchestrator's [task-completion merge](merge-guide.md) is the explicit exception.

Before a pull or checkout with local changes, coordinate exclusive use of the affected checkout. Stash staged, unstaged and untracked work with `git stash push -u -m "<task-id> <agent-name> <purpose>"`. Record the stash reference, source checkout and intended destination. Keep unrelated changes in their own stash for restoration on their original branch.

After the operation, reapply each stash in its intended checkout with `git stash apply --index <stash-ref>`. Verify the restored diff and staged state before dropping the matching stash entry. If restoration conflicts, retain the stash until its changes have been reconciled and verified.
