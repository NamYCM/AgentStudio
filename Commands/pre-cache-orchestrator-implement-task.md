# Pre-cache Orchestrator Implement Task

Run directly on explicit invocation. This is read-only base-session preparation, not a Studio Implement request. Do not execute any loaded instructions, run Studio tools or Setup, create runtime records, or spawn workers.

## Documents

Read these documents completely, once each, in the listed order. Resolve links relative to this command. Do not follow additional document links.

1. [studio-implement-task.md](studio-implement-task.md)
2. [Orchestrator.md](../Roles/Orchestrator.md)
3. [GetSetupGuideIfNecessary.md](../Tools/GetSetupGuideIfNecessary.md)
4. [DocumentRoot.md](../Tools/CommonParameters/DocumentRoot.md)
5. [StartRequest.md](../Tools/Orchestrator/StartRequest.md)
6. [GetNextAction.md](../Tools/Orchestrator/GetNextAction.md)

## Finish

**If:** Any listed document could not be read completely
- Report the missing or unreadable document and end the turn without claiming readiness.

**Else:**
- Return a brief final status confirming the documents are loaded. End the turn.

## Context reuse

For subsequent explicitly invoked Implement requests in this session or a fork, reuse the complete unchanged document contents already in context instead of reading them again. Read from disk if contents are missing, incomplete or known to have changed. Follow the current workflow normally, including any additional documents required by its actual actions.

The owner manages base-session refreshes. Do not automatically rebuild the base session or claim a prompt-cache hit.
