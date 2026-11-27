# Local changes and updates

Use rebase for routine synchronization. On a tracking branch, pull with `git pull --rebase`. The Orchestrator's [task-completion merge](merge-guide.md) is the explicit exception.

Before a pull or checkout with local changes, coordinate exclusive use of the affected checkout. Stash staged, unstaged and untracked work with `git stash push -u -m "<task-id> <agent-name> <purpose>"`. Record the stash reference, source checkout and intended destination. Keep unrelated changes in their own stash for restoration on their original branch.

After the operation, reapply each stash in its intended checkout with `git stash apply --index <stash-ref>`. Verify the restored diff and staged state before dropping the matching stash entry. If restoration conflicts, retain the stash until its changes have been reconciled and verified.
