# Codex event-driven orchestration

## Setup-only activation

Only run on the actual Codex host, not merely an installed CLI. Use [SaveSetup](../../Tools/SaveSetup.md), section codexEventWake, for all recorded observations.

- Step 1: Identify the actual Codex executable, version and configuration directory (CLI, desktop or IDE). Use the actual executable's `--version` and `features list` or supported equivalent. Pass the identified configuration directory as process-scoped `CODEX_HOME` for every feature command; do not rely on automatic home discovery or change persistent environment variables.

  For PowerShell, with the verified absolute paths in `$codexExe` and `$codexHome`:

  ```powershell
  $previous = $env:CODEX_HOME
  try {
      $env:CODEX_HOME = $codexHome
      & $codexExe features list
      $exitCode = $LASTEXITCODE
  } finally {
      $env:CODEX_HOME = $previous
  }
  ```

  **If:** The feature command fails
  - Verify the executable and configuration directory and retry with explicit CODEX_HOME before declaring a sandbox or capability blocker.

- Step 2: Select the applicable action. Verify the actual root normal/default-mode host supports isolated spawn and recognizes `wake_on_agent_messages`.

  **If:** Native verification remains valid for the observed host/version/configuration and enabled flag, or a recorded bounded-wait choice still applies
  - Return without repeating verification or prompting. Explicit manual Setup may revisit a bounded-wait choice.

  **Else if:** Unsupported or blocked
  - Save state unsupported or failed with the actual reason, then use bounded waits.

  **Else if:** Restart pending
  - Stop until the actual host has restarted in a fresh root normal/default-mode session. Recheck the effective flag, then follow [Live verification](#live-verification).

  **Else if:** Probe pending
  - Resume [Live verification](#live-verification) from the saved probe IDs and notifications; do not spawn duplicate probes.

  **Else if:** Flag already enabled
  - Run [Live verification](#live-verification) without additional permission or restart. Record the invoking request and this guide's authorization as consentReference if absent; do not claim separate permission to enable the flag.

  **Else if:** Flag disabled
  - Step 1: Obtain permission to enable the experimental feature, explaining that it changes local configuration, requires a restart and a two-worker verification. Reuse applicable prior authorization.

    **If:** Declined
    - Record the decline and use bounded waits; return.

  - Step 2: Run `features enable wake_on_agent_messages` with the same executable and CODEX_HOME, then verify the flag using `features list`. Record actual errors instead of assuming success. Do not hand-edit or commit user configuration.
  - Step 3: Save state pending_restart, actual consent and restart requirement. Request restart of the actual host into a fresh root normal/default-mode session and end Setup before production dispatch. After restart rerun readiness and recheck the effective flag, then run live verification.

Disable the flag only with explicit permission using `features disable wake_on_agent_messages` with the same executable and CODEX_HOME.

## Live verification

Use a fresh root normal/default-mode session without active goals, auto-continuation or incompatible stop hooks. A CLI flag listing is not proof of automatic wake.

- Step 1: Spawn two isolated workers with staggered harmless delays (e.g. 15 and 30 seconds) and distinct completion messages.
- Step 2: Before ending the turn, save state pending_probe, probeIds, invokingRequest, hostVersion, configScope, actual consentReference and pending evidence. End the turn without waiting or polling; keep Codex running.
- Step 3: On automatic completion notifications, record evidence. If one worker remains, end the turn again. Coalesced notifications count only if both arrive without polling.
- Step 4: Once both workers complete and automatic parent wake is verified, save state verified with actual evidence (IDs, turn boundaries, host version and configuration scope). Return to the invoking setup procedure and continue its request when ready.

  **If:** Verification fails or is interrupted
  - Reconcile saved probes and ask whether to retry or record failure and use bounded waits. User-triggered resume is not proof of automatic wake; do not use noninteractive codex exec.

## Production

Follow [Orchestrator](../../Roles/Orchestrator.md).
