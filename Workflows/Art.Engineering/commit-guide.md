# Engineer and Artist session commits

At session end, commit the changes you own in the repository containing the deliverable. Take turns with other workers on the same task branch so each commit contains one agent's work. A session with no changes needs no commit.

1. Read the **Task ID** from the Studio brief. Engineer and Artist sessions for every PM ticket under that brief share the same task branch.
2. Find the branch using [task branch lookup](../Art.Engineering.Orchestrator/Task-Branch-Lookup.md). Check out the existing match. If it is already checked out in another worktree, coordinate with its worker and commit there. If there is no match, create and check out `<task-id>-<short-title>` from the session's working base. Use a short hyphenated title. Recheck the branch list under exclusive access before creating it.
3. Follow [local changes and updates](../Art.Engineering.Orchestrator/Local-Changes-and-Updates.md) for any checkout or pull. On the task branch, stage your session's files or hunks and inspect the entire staged diff. Commit when the diff contains exactly your intended changes.
4. Write the subject and body as separate paragraphs using the format below. Verify the branch, commit contents and message with `git log -1 --stat`, then keep exclusive use of this worktree through the document snapshot.
5. From the worktree containing the verified project commit, run the [document snapshot script](../../Tools/document_snapshot.py) with `python "<studio-root>/Tools/document_snapshot.py" "<document-root>"`. Supply the [resolved document root](../Art.Engineering.Game-Design.Orchestrator.Project-Manager.QA/Records.md) initialized by Setup. Include the branch, project commit ID and snapshot outcome in your handoff. Report snapshot failures with the successful project commit ID.

```text
<type>: <short summary>

<AgentModelName> <role-name>: <brief description of the work>
```

Choose one type from `fix`, `feature`, `chore`, `refactor`, `resolve-conflict` or `asset`. Use `asset` when the main change creates or updates assets, including VFX. Use the role name from the assignment in the body. Use the observed model name when available, otherwise the configured model name.

## Task branch lookup

Follow [Task branch lookup](../Art.Engineering.Orchestrator/Task-Branch-Lookup.md).

## Local changes and updates

Follow [Local changes and updates](../Art.Engineering.Orchestrator/Local-Changes-and-Updates.md).
