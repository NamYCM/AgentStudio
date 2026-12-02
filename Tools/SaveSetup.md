# SaveSetup

The sole writer of `<document-root>/Studio/Setup.json`. Invoke from Setup or an authorized Setup extension. Python 3.10+, standard library. Do not read source or hand-edit Setup.json.

## Execute

Supply a nonempty JSON object containing the fields to create or change. Use UTF-8 JSON on stdin or a file:

```powershell
python -B "<studio-root>/Tools/save_setup.py" --document-root "<document-root>" --input "<input-json-path>"
```

Use the actual resolved document root. Omit `--input` to pipe one JSON object on stdin. For Windows PowerShell 5.1 ensure native pipeline input is UTF-8.

Objects merge recursively; arrays and scalar values replace the previous value. Omitted fields and existing unknown historical fields are preserved. New unknown fields or invalid types are rejected, except inside documented evidence payloads. Do not send an entire legacy record as a patch. There is no deletion operation.

## Input schema

All values, including revision, dates, roots, verification and consent, come from the agent's actual observations and decisions. The tool never generates metadata, verifies the host, installs software, changes configuration outside this file, or grants consent.

| Field | Type / meaning |
|---|---|
| schemaVersion | Integer 1 |
| policyVersion | String agent-tiers-skills-v2 |
| revision | Nonempty unique revision string supplied by caller |
| verifiedAtUtc | ISO 8601 UTC timestamp of actual verification, e.g. 2026-12-02T08:00:00Z |
| consentReference | Nonempty authorization reference |
| projectRoot, studioRoot, documentRoot | Absolute resolved paths; Studio/document roots must match invocation |
| tiers | Object with exactly High, Medium and Low when complete; each has nonempty model and reasoningEffort strings |
| hostCapabilities | Object: host (string), supportedControls (evidence), evidence (evidence) |
| skillSetup | Object: repository, installationMethod, installationLocation (strings); installedRevision (string or null, optional); allSkillsVerified (boolean); configurationPaths (object mapping labels to paths); setupSkillOutcome (evidence) |
| codexEventWake | Optional Codex object, described below |
| unitySetup | Optional Unity object, described below |
| status | complete or incomplete |
| blockers | Optional array of nonempty strings |

Evidence is a nonempty string, JSON object or array; it preserves host-specific evidence structure. For required evidence in a complete record, it must not be empty. All core fields above except optional fields are required for complete setup; allSkillsVerified must be true. The first incomplete save needs status: incomplete; include the known fields, omit unavailable values rather than inventing them. Subsequent incomplete saves may add sections as they become available.

### Codex fields

- schemaVersion (integer 1), state (verified, declined, unsupported, pending_restart, pending_probe, failed), mode (native only for verified; bounded otherwise).
- hostVersion, configScope, consentReference, declineReason, blocker (nonempty strings when supplied).
- evidence and invokingRequest (evidence payloads); probeIds (array of nonempty strings).

For complete core setup on Codex, record schemaVersion, state, mode, consentReference or declineReason, and evidence/blocker/decline reason. Verified native wake also requires actual hostVersion, configScope and evidence. Pending restart/probe requires core status incomplete.

### Unity fields

- projectPath (absolute), projectVersion and consentReference (strings).
- components (object with unityCli, testFramework and uloop evidence payloads).
- roleSynchronization (evidence), blockers (array of nonempty strings), status (complete or incomplete).

Unity setup status is separate from core status. Follow the Unity guide for verification requirements; never mark verification complete just because the JSON is valid.

## Examples

Update only the confirmed Medium model (all other fields stay unchanged):

```json
{
  "tiers": {
    "Medium": {
      "model": "actual-approved-model"
    }
  }
}
```

Save pending restart after the authorized Codex flag change; supply actual values instead of example references:

```json
{
  "status": "incomplete",
  "codexEventWake": {
    "schemaVersion": 1,
    "state": "pending_restart",
    "mode": "bounded",
    "consentReference": "owner approval reference",
    "hostVersion": "observed version",
    "configScope": "observed scope"
  }
}
```

## Result

Exit 0 and one JSON object containing status: ok, recordPath, revision (null if not supplied yet) and setupStatus. Nonzero and status: error means no valid replacement was saved. Correct the reported fields and retry. A malformed existing JSON file is not overwritten; reconcile it before continuing. Locking covers read/merge/write and uses the existing visible lock mechanism. Failed validation preserves the previous file.

Use the [readiness check](GetSetupGuideIfNecessary.md) for the existing Setup gate.
