# Local changes and updates

Use rebase for routine synchronization.

**Before a pull or checkout**

**If:** Local changes exist
- Step 1: Stash staged, unstaged and untracked work with `git stash push -u -m "<task-id> <agent-name> <purpose>"`.
- Step 2: Record the stash reference, source checkout and intended destination. Keep unrelated changes in their own stash for restoration on their original branch.

**If:** Pulling a tracking branch
- Step 1: Pull with `git pull --rebase`.

**After the operation**

**For each:** Stash
- Step 1: Reapply it in its intended checkout with `git stash apply --index <stash-ref>`.
- Step 2: Verify the restored diff and staged state.

  **If:** Restoration conflicts
  - Step 1: Retain the stash until its changes have been reconciled and verified.

  **Else:**
  - Step 1: Drop the matching stash entry after verification.
