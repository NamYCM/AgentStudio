# Codex event-driven orchestration

Applies only to the live Codex root Orchestrator in normal/default mode with verified native agent-message wake support. PM intake, roles, task assignments and independent review remain unchanged. Experimental opt-in, not OS sleep or hard enforcement.

## Setup-only activation

Called from Setup.md only for the actual Codex host, including migration of an existing setup. Use [SaveSetup](../../Tools/SaveSetup.md) for all Setup.json writes, including pending restart/probe checkpoints; never hand-edit JSON. Do not run on another host merely because a Codex executable is installed.

- Step 1: Identify the actual local Codex runtime/configuration used by the controller (CLI, app or IDE), version and configuration scope. Run the actual executable's `codex --version` and `codex features list` or supported equivalent. Verify that wake_on_agent_messages is recognized, isolated native spawn is supported, and current session is root normal/default mode. Reuse the Python interpreter verified during global Setup. A CLI on PATH may differ from the app runtime. Do not change the wrong configuration or enable unrelated features.
- Step 2: Before changing settings or running a probe, ask the owner: "Enable experimental Codex agent-message wake-up? It lets AgentStudio end the Orchestrator's turn after dispatching workers and resume on their messages, avoiding parent inference while idle. It changes local Codex user configuration (may affect other sessions), requires restarting Codex and may vary by version. Allow enabling and a small two-worker verification test?" If already enabled ask consent to use and verify without rewriting it. Setup invocation is not permission for this optional feature.
- Step 3: Act on authorization and capabilities.

  **If:** Declined, unsupported or blocked
  - Step 1: Record the reason and retain native bounded waits. No change on decline or repeat prompt during ordinary commands.

  **Else if:** Explicitly authorized and supported, and flag disabled
  - Step 1: Use the actual executable's `codex features enable wake_on_agent_messages`.

  Do not hand-edit TOML or commit user configuration. Respect sandbox/approval requirements. Record errors rather than assume success.
- Step 4: Verify the exact flag is true in effective configuration with `codex features list`.

  **If:** Flag changed
  - Step 1: Save consent, pending restart and core status incomplete using SaveSetup.
  - Step 2: Request restart of actual host and a fresh root normal-mode session and end Setup at this boundary. Do not spawn production workers in the old session.
  - Step 3: Rerun Setup.md or original Implement after restart; recheck flag without repeating unrelated approved setup.

  CLI listing alone does not verify app runtime.
- Step 5: Run the live smoke test below before marking mode verified. Persist pending probe, probeIds, invokingRequest and core status incomplete using SaveSetup before yielding. On automatic completion notifications record evidence (IDs, turn boundaries, host/version/config scope and outcome). Finish Setup and continue the invoking Implement if applicable.

  **If:** Interrupted or wake fails
  - Step 1: Explicitly resume Setup and reconcile probes; ask whether to retry or use bounded waits.

  Do not poll. User-triggered resume is not proof of wake.
- Step 6: Use SaveSetup to update codexEventWake: schemaVersion:1, hostVersion, configScope, consentReference or declineReason, mode ("native" only after live verification; otherwise "bounded"), state ("verified", "declined", "unsupported", "pending_restart", "pending_probe", or "failed"), and evidence or blocker. Preserve existing records. Pending approved setup is incomplete until resolved; optional decline/unsupported/failure with bounded fallback does not block other Setup. Manual Setup may revisit recorded choice. Known host/version/config change invalidates affected evidence. To disable later ask permission and use actual executable's `codex features disable wake_on_agent_messages`; do not disable a preexisting feature without consent.

## Live verification

Fresh root normal/default-mode session, no active goal/auto-continuation or incompatible stop hooks.

- Step 1: Spawn two isolated native workers with harmless staggered delays (e.g. 15 and 30 seconds via host shell) and distinct completion messages. Dispatch both before ending parent turn.
- Step 2: Record IDs and pending verification, then give a brief final "AgentStudio setup: awaiting wake verification" and end turn. Do not call wait_agent or poll. Keep host running; closing process is not yielding.
- Step 3: On completion (which should start a new parent turn without user input), record first result.

  **If:** Another worker remains
  - Step 1: Yield again.

- Step 4: Verify both results; if available inspect sanitized turn/event metadata after the test for no intervening parent inference.

  **If:** Notifications coalesce
  - Step 1: Verify both arrived without polling.

  User-driven check is not proof. Do not use one-shot noninteractive codex exec.

  **If:** Host cannot wake or goal forces continuation
  - Step 1: Use bounded waits.

## Production

Follow the trigger-driven [Orchestrator](../../Roles/Orchestrator.md). For YIELD, use [native yield/wait](../../Tools/ActionGuide/Orchestrator/Yield.md). For interrupted work after host shutdown, invoke Resume.
