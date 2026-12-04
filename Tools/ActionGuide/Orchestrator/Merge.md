# Orchestrator task-completion merge

On the final required PASS, use the reviewer's verdict as the completion evidence for the reviewed revision and begin step 1 immediately. For a clean merge, the Orchestrator verifies Git integration and cleanup only. Do not invoke `verification-before-completion` to recheck the deliverable, reopen QA evidence, launch the Editor, or rerun tests before or after merging. Step 4 covers conflict resolution.

- Step 1: Take the Task ID from the Studio brief and use [task branch lookup](../../../Workflows/Art.Engineering.Orchestrator/Task-Branch-Lookup.md).

  **If:** No task branch exists
  - Step 1: Skip integration for that repository (Steps 2–7).

  **Else:**
  - Step 1: Confirm the branch tip includes all accepted session commits and record its commit ID as <task-tip> and its exact short branch name as <task-branch>.
- Step 2: Prepare the target using the shared [checkout and rebase rules](../../../Workflows/Art.Engineering.Orchestrator/Local-Changes-and-Updates.md).

  **If:** Local `develop` exists
  - Step 1: Use its existing checkout, or switch to `develop`.

  **Else if:** Only remote-tracking `develop` exists
  - Step 1: Check out a local tracking copy.

  **Else:**
  - Step 1: Create `develop` from the current branch with `git switch -c develop`.

  Synchronize any tracking branch before integrating. Keep unrelated local work stashed until the merge is complete.
- Step 3: On `develop`, run `git merge-base --is-ancestor <task-tip> HEAD`.

  **If:** Exit 0
  - Step 1: Treat the accepted tip as already integrated, including when `develop` was just created at that tip.

  **Else if:** Exit 1
  - Step 1: Record the pre-merge develop tip. Set <subject> to `Merge branch <from-branch-name> into <destination-branch-name>`, substituting the exact task branch name and destination branch name (currently `develop`). Run `git merge --no-ff -m "<subject>" <task-tip>` to create a merge commit even when a fast-forward is possible.

  **Else:**
  - Step 1: Investigate the exit code before proceeding.
- Step 4: Handle merge conflicts.

  **If:** Merge conflicts
  - Step 1: Leave the merge pending on `develop`.
  - Step 2: [Assign an Engineering subagent](../../../Workflows/Orchestrator/spawn_sub_agent.md) the merge checkout, conflicted paths and accepted task intent. The Engineer resolves and stages the files in that checkout, runs the affected checks and hands control back with their results.

    **If:** Passing handoff
    - Step 1: The Orchestrator verifies that `git ls-files -u` is empty and completes the pending merge with `git commit -m "<subject>"`.
- Step 5: Verify that `git merge-base --is-ancestor <task-tip> develop` succeeds.

  **If:** New merge
  - Step 1: Verify that its first parent is the pre-merge `develop` tip and its second parent is the accepted task tip.
  - Step 2: Verify that `git log -1 --format=%s develop` matches the expected subject exactly.

  From the verified `develop` worktree, run the [Document Snapshot guide](../../DocumentSnapshot.md) using the [resolved document root](../../CommonParameters/DocumentRoot.md). Run it for both new merges and already-integrated tips. Record the snapshot outcome alongside the integration result. Restore stashed work in its intended checkout using the shared checkout rules.
- Step 6: Before cleanup, verify that each existing task-branch copy selected for deletion still points to the recorded task tip.

  **If:** Branch is checked out
  - Step 1: Switch that worktree away from the branch after preserving its work.

  **If:** Worker or saved changes still need the branch
  - Step 1: Keep it and report the blocker.
- Step 7: Check configured remotes for the exact task branch using `git ls-remote --heads <remote> refs/heads/<task-branch>`. Resolve lookup errors or ambiguous matches before cleanup.

  **If:** Remote copy exists
  - Step 1: Ask the user **“Delete remote and local, or local only?”** Identify the remote and branch and wait for their choice.

  **Else:**
  - Step 1: Continue without confirmation for a local-only branch.

  **If:** Remote and local cleanup authorized
  - Step 1: Fetch the destination branch from that remote with `git fetch <remote> refs/heads/develop`. Verify that the observed remote task tip equals the accepted tip and that `git merge-base --is-ancestor <remote-task-tip> FETCH_HEAD` succeeds. Delete with `git push --force-with-lease=refs/heads/<task-branch>:<remote-task-tip> <remote> :refs/heads/<task-branch>`. Verify the remote lookup succeeds and returns no match before local deletion. If verification or deletion fails, stop and report the blocker. Publishing develop is a separate decision.

  **If:** Local cleanup is authorized or no confirmation is required (and any selected remote cleanup has verified)
  - Step 1: From develop, recheck the local task tip and delete the local copy, if present, with `git branch -d -- <task-branch>`. Verify `git show-ref --verify --quiet refs/heads/<task-branch>` exits 1.
- Step 8: Record each repository’s merge commit, already-integrated tip or absence of a task branch, plus the cleanup outcome.

  **If:** Non-recorded work
  - Step 1: Mark the task Done only after integration and the selected cleanup are verified in every applicable repository.

- Step 9: Handle the recorded action continuation.

  **If:** Recorded MERGE action
  - Step 1: Run [RecordMerge](../../Orchestrator/RecordMerge.md) only after integration and selected cleanup are verified; return to [Next Action](../../../Roles/Orchestrator.md#6-next-action).
