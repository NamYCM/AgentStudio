# Engineer and Artist session commits

At session end, commit your session's changes in the repository containing the deliverable. Each commit must contain only the session's intended changes. A session with no changes needs no commit.

- Step 1: Read the **Task ID** from the Studio brief. Engineer and Artist sessions for every PM ticket under that brief share the same task branch.
- Step 2: Find the branch using [task branch lookup](../Art.Engineering.Orchestrator/Task-Branch-Lookup.md).

  **If:** Existing match
  - Step 1: Check out the match. If already checked out in another worktree, commit in that worktree.

  **Else:**
  - Step 1: Recheck the branch list before creating it.
  - Step 2: Create and check out `<task-id>-<short-title>` from the session's working base. Use a short hyphenated title.
- Step 3: Follow [local changes and updates](../Art.Engineering.Orchestrator/Local-Changes-and-Updates.md) for any checkout or pull. On the task branch, stage your session's files or hunks and inspect the entire staged diff. Commit when the diff contains exactly your intended changes.
- Step 4: Write the subject and body as separate paragraphs using the format below. Verify the branch, commit contents and message with `git log -1 --stat`.
- Step 5: From the worktree containing the verified project commit, run the [Document Snapshot guide](../../Tools/DocumentSnapshot.md). Supply the [resolved document root](../../Tools/CommonParameters/DocumentRoot.md) initialized by Setup. Include the branch, project commit ID and snapshot outcome in your handoff.

  **If:** Snapshot fails
  - Step 1: Report the failure with the successful project commit ID.

```text
<type>: <short summary>

<AgentModelName> <role-name>: <brief description of the work>
```

Choose one type from `fix`, `feature`, `chore`, `refactor`, `resolve-conflict` or `asset`. Use `asset` when the main change creates or updates assets, including VFX. Use the role name from the assignment in the body. Use the observed model name when available, otherwise the configured model name.

## Task branch lookup

Follow [Task branch lookup](../Art.Engineering.Orchestrator/Task-Branch-Lookup.md).

## Local changes and updates

Follow [Local changes and updates](../Art.Engineering.Orchestrator/Local-Changes-and-Updates.md).
