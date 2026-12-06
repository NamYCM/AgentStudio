# ActiveWakeOnAgentMessages

- Step 1: Identify the actual Codex executable (`$codexExe`), its version (`--version`) and configuration directory (`$codexHome`). Run `features list` with process-scoped `CODEX_HOME`.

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

  **If:** Command fails
  - Check the executable and configuration directory and retry before reporting a blocker.

- Step 2: Use [SaveSetup](../../Tools/SaveSetup.md), section codexEventWake, with the observed result; pass blockers: [] when resolved.

  **If:** Restart pending and actual host has not restarted
  - Request restart and stop.

  **Else if:** Flag enabled
  - Save state verified, hostVersion, configScope and evidence with wakeOnAgentMessages: true.

  **Else if:** Feature unsupported or blocked
  - Save state unsupported or failed with the actual blocker.

  **Else if:** Flag disabled
  - Step 1: Reuse the recorded choice or ask permission to enable and restart Codex.

    **If:** Declined
    - Save state declined with declineReason; return.

  - Step 2: Run `features enable wake_on_agent_messages` using the same executable and CODEX_HOME. Recheck the flag.

    **If:** Enabling or rechecking fails
    - Save state failed with the actual blocker; return.
  - Step 3: Save state pending_restart with consentReference, request restart and stop.

- Step 3: Return to the invoking setup procedure.
