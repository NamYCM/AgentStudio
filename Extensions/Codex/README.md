# Codex event-driven orchestration

Applies only to the live Codex root Orchestrator in normal/default mode with verified native agent-message wake support. PM intake, roles, task assignments and independent review remain unchanged. Experimental opt-in, not OS sleep or hard enforcement.

## Setup-only activation

Called from full Setup or the readiness checker only for the actual Codex host, including repair of an existing setup. Use [SaveSetup](../../Tools/SaveSetup.md) for all Setup.json writes, including pending restart/probe checkpoints; never hand-edit JSON. Do not run on another host merely because a Codex executable is installed.

- Step 1: Identify the actual local Codex runtime/configuration used by the controller (CLI, app or IDE), version and configuration scope. Run the actual executable's `codex --version` and `codex features list` or supported equivalent. Verify that wake_on_agent_messages is recognized, isolated native spawn is supported, and current session is root normal/default mode. Reuse the Python interpreter verified during global Setup. A CLI on PATH may differ from the app runtime. Do not change the wrong configuration or enable unrelated features.
- Step 2: Reuse the recorded choice when repairing or resuming Setup. Do not repeat a confirmed decline or prompt again for already-authorized restart/probe work.

  **If:** Recorded native wake verification is still valid
  - Return to the invoking setup procedure without repeating the probe.

  **Else if:** Recorded decline or bounded-wait choice still applies, or the feature is unsupported or blocked
  - Record the actual reason with [SaveSetup](../../Tools/SaveSetup.md) if missing or changed, retain bounded waits and return to the invoking setup procedure. Do not prompt again during ordinary commands.

  **Else if:** The flag is already enabled in the effective configuration of the actual supported host
  - Use the invoked Setup/readiness procedure as authorization for the harmless live verification. Do not ask for additional permission, rewrite the flag or request a restart solely because the wake record is missing. If no prior consentReference exists, record the actual invoking request and this setup procedure's authorization for verification of a pre-enabled flag; do not claim the owner separately approved enabling it. Preserve any pending restart/probe boundary.

  **Else if:** The flag is disabled and enabling it has not been authorized
  - Ask the owner: "Enable experimental Codex agent-message wake-up? It lets AgentStudio end the Orchestrator's turn after dispatching workers and resume on their messages, avoiding parent inference while idle. It changes local Codex user configuration (may affect other sessions), requires restarting Codex and may vary by version. Allow enabling and a small two-worker verification test?"

    **If:** Declined
    - Record the decline with SaveSetup, retain bounded waits and return to the invoking setup procedure.

- Step 3: Enable the flag only if disabled, supported and explicitly authorized. Use the actual executable's `codex features enable wake_on_agent_messages`. Do not hand-edit TOML or commit user configuration. Respect sandbox/approval requirements. Record errors rather than assume success.
- Step 4: Verify the exact flag is true in effective configuration with `codex features list`.

  **If:** Flag changed
  - Step 1: Save actual consent and state pending_restart with section codexEventWake using SaveSetup.
  - Step 2: Request restart of actual host and a fresh root normal-mode session and end Setup at this boundary. Do not spawn production workers in the old session.
  - Step 3: Rerun the readiness checker through Setup or the original Implement after restart; recheck flag without repeating unrelated approved setup.

  CLI listing alone does not verify app runtime.
- Step 5: Run the live smoke test below before marking mode verified. Persist state pending_probe, probeIds, invokingRequest and actual consentReference (including the pre-enabled verification authorization when applicable) with section codexEventWake using SaveSetup before yielding. On automatic completion notifications record evidence (IDs, turn boundaries, host/version/config scope and outcome). Finish Setup and continue the invoking Implement if applicable.

  **If:** Interrupted or wake fails
  - Explicitly resume Setup and reconcile probes; ask whether to retry or use bounded waits.

  Do not poll. User-triggered resume is not proof of wake.
- Step 6: Use SaveSetup to update section codexEventWake with actual hostVersion, configScope, consentReference or declineReason, state ("verified", "declined", "unsupported", "pending_restart", "pending_probe", or "failed"), and evidence or blocker. Python derives schemaVersion, mode and core status. Preserve existing records. Pending approved setup is incomplete until resolved; optional decline/unsupported/failure with bounded fallback does not block other Setup. Manual Setup may revisit recorded choice. Known host/version/config change invalidates affected evidence. To disable later ask permission and use actual executable's `codex features disable wake_on_agent_messages`; do not disable a preexisting feature without consent.

## Live verification

Fresh root normal/default-mode session, no active goal/auto-continuation or incompatible stop hooks.

- Step 1: Spawn two isolated native workers with harmless staggered delays (e.g. 15 and 30 seconds via host shell) and distinct completion messages. Dispatch both before ending parent turn.
- Step 2: Record IDs and pending verification, then give a brief final "AgentStudio setup: awaiting wake verification" and end turn. Do not call wait_agent or poll. Keep host running; closing process is not yielding.
- Step 3: On completion (which should start a new parent turn without user input), record first result.

  **If:** Another worker remains
  - Yield again.

- Step 4: Verify both results; if available inspect sanitized turn/event metadata after the test for no intervening parent inference.

  **If:** Notifications coalesce
  - Verify both arrived without polling.

  User-driven check is not proof. Do not use one-shot noninteractive codex exec.

  **If:** Host cannot wake or goal forces continuation
  - Use bounded waits.

## Production

Follow the trigger-driven [Orchestrator](../../Roles/Orchestrator.md). Python selects WAIT or END_TURN from the verified Setup record. For interrupted work after host shutdown, invoke Resume.
