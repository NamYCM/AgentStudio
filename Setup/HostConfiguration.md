# Host configuration

Repair only missing or invalid host observations and tier choices. Preserve supported approved values; Medium is the worker default. Keep the current Orchestrator model unchanged.

- Step 1: Inspect actual host dispatch controls and supported High/Medium/Low model and reasoning-effort mappings. Ask only for missing or unsupported choices.
- Step 2: Check dispatch capability.

  **If:** Required controls unavailable
  - Request a supported substitute and perform bootstrap configuration directly until dispatch is available.

  **Else:**
  - Follow [Use configured workers](../Workflows/Orchestrator/spawn_sub_agent.md) and independent verification.

- Step 3: Use [SaveSetup](../Tools/SaveSetup.md) with section host and actual hostCapabilities and tier observations. Supply unresolved blockers, or an empty blockers array after verification.
