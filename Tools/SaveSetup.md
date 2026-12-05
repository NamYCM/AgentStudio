# SaveSetup

The sole public writer of <document-root>/Studio/Setup.json. The readiness checker shares its internal locked writer for automatic migrations. Never hand-edit Setup.json.

## Execute

```powershell
python -B "<studio-root>/Tools/save_setup.py" --document-root "<document-root>" --input "<input-json-path>"
```

- --document-root: [DocumentRoot](CommonParameters/DocumentRoot.md).
- --input: UTF-8 JSON file path; alternatively pipe one UTF-8 JSON object on stdin.

Supply section, observations (actual verified facts and approved choices), and optional blockers (array of actual unresolved reasons, empty when resolved). Python generates the record structure, roots, revision, schema/policy version, verification timestamp on complete validation, wake mode, and overall status. Omitted observations preserve existing values. Never supply fabricated evidence, consent, or generated metadata.

| Section | Observations |
|---|---|
| project | projectRoot (absolute), consentReference |
| host | hostCapabilities (host, supportedControls, evidence), tiers (High, Medium, Low; each model and reasoningEffort) |
| skills | repository, installationMethod, installationLocation, installedRevision (optional string or null), allSkillsVerified (boolean), configurationPaths (path map), setupSkillOutcome (evidence) |
| codexEventWake | state (verified, declined, unsupported, pending_restart, pending_probe, failed), hostVersion, configScope, consentReference or declineReason, evidence or blocker, optional probeIds and invokingRequest |
| unity | projectPath, projectVersion, consentReference, components (unityCli, testFramework, uloop evidence), roleSynchronization, blockers, verified (boolean representing actual Unity verification) |
| finalization | verified (true only after applicable Setup.md sections 2–4 verify), evidence (actual outcome or documented non-applicability) |

Evidence is a nonempty string, object or array. For native wake verification supply fresh actual hostVersion, configScope and evidence, never infer from the flag alone. Pending wake is incomplete; decline/unsupported/failure with documented fallback may be complete. Unity status remains independent. Newly created records track initial finalization separately from core readiness, so an interrupted setup cannot skip those steps. Existing records are not forced to repeat finalization.

Example partial repair (substitute actual approved model):

```json
{"section":"host","observations":{"tiers":{"Medium":{"model":"actual-approved-model"}}},"blockers":[]}
```

**If:** Exit 0 / status: ok
- Use the returned recordPath, revision and setupStatus. Incomplete records may be saved while other sections need repair.

**Else:**
- Resolve the reported input or record error before retrying. A malformed existing record is not overwritten.

Use [GetSetupGuideIfNecessary](GetSetupGuideIfNecessary.md) for readiness.
