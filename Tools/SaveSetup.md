# SaveSetup

Never hand-edit Setup.json.

## Execute

```powershell
python -B "<studio-root>/Tools/save_setup.py" --document-root "<document-root>" --input "<input-json-path>"
```

- `--document-root`: [DocumentRoot](CommonParameters/DocumentRoot.md).
- `--input`: UTF-8 JSON file path; alternatively pipe one UTF-8 JSON object on stdin.

Supply section, observations (actual verified facts and approved choices), and optional blockers (array of actual unresolved reasons, empty when resolved). Supply only new or changed observations. Never supply fabricated evidence, consent, or generated metadata.

| Section | Observations |
|---|---|
| project | projectRoot (absolute), consentReference |
| host | hostCapabilities (host, supportedControls, evidence), tiers (High, Medium, Low; each model and reasoningEffort) |
| skills | repository, installationMethod, installationLocation, installedRevision (optional string or null), allSkillsVerified (boolean), configurationPaths (path map), setupSkillOutcome (evidence) |
| codexEventWake | state (verified, declined, unsupported, pending_restart, failed), hostVersion, configScope, evidence or blocker, consentReference for enabling/restart, declineReason for decline |
| unity | projectPath, projectVersion, consentReference, components (unityCli, testFramework, uloop evidence), roleSynchronization, blockers, verified (boolean representing actual Unity verification) |
| finalization | verified (true only after applicable Setup.md sections 2–4 verify), evidence (actual outcome or documented non-applicability) |

For skills, allSkillsVerified refers to the [required skills](../Setup/Skills.md#required-skills). Evidence is a nonempty string, object or array. For codexEventWake state verified, supply actual hostVersion, configScope and evidence containing wakeOnAgentMessages: true from the effective feature check.

Example partial repair (substitute actual approved model):

```json
{"section":"host","observations":{"tiers":{"Medium":{"model":"actual-approved-model"}}},"blockers":[]}
```

**If:** Nonzero exit or status is not `ok`
- Resolve the reported error before retrying; do not overwrite malformed records.

**Else:**
- Use the returned `setupStatus` for subsequent setup instructions.

Use [GetSetupGuideIfNecessary](GetSetupGuideIfNecessary.md) for readiness.
