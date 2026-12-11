"""Setup.json contract shared by its writer and readiness check."""
from datetime import datetime, timedelta
import json
import sys
from pathlib import Path

from json_store import atomic_write, read, now, new_id

TIERS = ("High", "Medium", "Low")
POLICY = "agent-tiers-skills-v2"
STATES = ("verified", "declined", "unsupported", "pending_restart", "failed")
# Retain support for reading old pending probes, but do not accept new ones.
LEGACY_WAKE_STATES = STATES + ("pending_probe",)
# Evidence payloads intentionally retain host-specific details. Their enclosing
# fields are fixed; arbitrary new fields elsewhere are rejected on input.
TEXT = "text"
EVIDENCE = "evidence"
TEXTS = "texts"
OPTIONAL_TEXT = "optional_text"
PATHS = "paths"
TIER = {"model": TEXT, "reasoningEffort": TEXT}
SCHEMA = {
    "schemaVersion": 1,
    "policyVersion": (POLICY,),
    "revision": TEXT,
    "verifiedAtUtc": "utc",
    "consentReference": TEXT,
    "projectRoot": "path",
    "studioRoot": "path",
    "documentRoot": "path",
    "tiers": {tier: TIER for tier in TIERS},
    "hostCapabilities": {"host": TEXT, "supportedControls": EVIDENCE, "evidence": EVIDENCE,
                         "needsVerification": bool, "pythonRuntime": {"executable": TEXT, "version": TEXT}},
    "skillSetup": {
        "repository": TEXT, "installationMethod": TEXT, "installationLocation": TEXT,
        "installedRevision": OPTIONAL_TEXT, "allSkillsVerified": bool,
        "configurationPaths": PATHS, "setupSkillOutcome": EVIDENCE,
    },
    "codexEventWake": {
        "schemaVersion": 1, "hostVersion": TEXT, "configScope": TEXT,
        "consentReference": TEXT, "declineReason": TEXT, "mode": ("native", "bounded"),
        "state": LEGACY_WAKE_STATES, "evidence": EVIDENCE, "blocker": TEXT,
        "probeIds": TEXTS, "invokingRequest": EVIDENCE, "needsVerification": bool,
    },
    "unitySetup": {
        "projectPath": "path", "projectVersion": TEXT, "consentReference": TEXT,
        "components": {"unityCli": EVIDENCE, "testFramework": EVIDENCE, "uloop": EVIDENCE},
        "roleSynchronization": EVIDENCE, "blockers": TEXTS, "status": ("complete", "incomplete"),
    },
    "status": ("complete", "incomplete"),
    "blockers": TEXTS,
    "sectionBlockers": EVIDENCE,
    "initialSetupPending": bool,
    "initialSetupFinalization": {"evidence": EVIDENCE, "verified": bool},
}


def is_codex_host(host):
    return isinstance(host, str) and "codex" in host.casefold()


def nonempty_text(value):
    return isinstance(value, str) and bool(value.strip())


def matches(value, rule):
    if rule is bool:
        return type(value) is bool
    if type(rule) is int:
        return type(value) is int and value == rule
    if isinstance(rule, tuple):
        return isinstance(value, str) and value in rule
    if rule == TEXT:
        return nonempty_text(value)
    if rule == OPTIONAL_TEXT:
        return value is None or nonempty_text(value)
    if rule == TEXTS:
        return isinstance(value, list) and all(nonempty_text(x) for x in value)
    if rule == PATHS:
        return isinstance(value, dict) and all(nonempty_text(k) and nonempty_text(v) for k, v in value.items())
    if rule == EVIDENCE:
        return nonempty_text(value) or isinstance(value, (dict, list))
    if rule == "path":
        return nonempty_text(value) and Path(value).is_absolute()
    if rule == "utc":
        if not nonempty_text(value):
            return False
        try:
            stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
            return "T" in value and stamp.utcoffset() == timedelta(0)
        except ValueError:
            return False
    raise AssertionError("Unknown schema rule")


def shape_errors(value, schema=SCHEMA, prefix="", reject_unknown=False):
    if not isinstance(value, dict):
        return [(prefix or "Setup") + ": expected JSON object"]
    errors = []
    for key, item in value.items():
        name = prefix + "." + key if prefix else key
        if key not in schema:
            if reject_unknown:
                errors.append(name + ": unknown field")
            continue
        rule = schema[key]
        if isinstance(rule, dict):
            errors.extend(shape_errors(item, rule, name, reject_unknown))
        elif not matches(item, rule):
            errors.append(name + ": invalid value or type")
    return errors


def merge(previous, patch):
    result = dict(previous)
    for key, value in patch.items():
        old = result.get(key)
        result[key] = merge(old, value) if isinstance(old, dict) and isinstance(value, dict) else value
    return result


def required(record, fields, prefix=""):
    return [prefix + key + ": required for complete setup"
            for key in fields if key not in record or not record[key]]


# The repair order is code-owned. Values not derivable from observations are
# never fabricated by a migration.
GUIDES = {
    "project": "Setup/ProjectConfiguration.md",
    "host": "Setup/HostConfiguration.md",
    "codexEventWake": "Extensions/Codex/ActiveWakeOnAgentMessages.md",
    "skills": "Setup/Skills.md",
}
SECTIONS = {
    "project": {"projectRoot": "path", "consentReference": TEXT},
    "host": {"hostCapabilities": {"host": TEXT, "supportedControls": EVIDENCE, "evidence": EVIDENCE},
             "tiers": SCHEMA["tiers"]},
    "skills": SCHEMA["skillSetup"],
    "codexEventWake": {**{k: v for k, v in SCHEMA["codexEventWake"].items()
                          if k not in {"schemaVersion", "mode", "needsVerification", "probeIds", "invokingRequest"}},
                       "state": STATES},
    "unity": {k: v for k, v in SCHEMA["unitySetup"].items() if k != "status"} | {"verified": bool},
    "finalization": {"verified": bool, "evidence": EVIDENCE},
}


def obj(value):
    return value if isinstance(value, dict) else {}


def setup_issues(record, document_root, studio_root, project_root=None):
    issues = {key: [] for key in GUIDES}
    project = issues["project"]
    project.extend(required(record, ("consentReference", "projectRoot", "studioRoot", "documentRoot")))
    for key, expected in (("documentRoot", document_root), ("studioRoot", studio_root),
                          ("projectRoot", project_root)):
        value = record.get(key)
        if key in record and not matches(value, "path"):
            project.append(key + ": invalid absolute path")
        elif value and expected is not None and Path(value).resolve() != Path(expected).resolve():
            project.append(key + ": root changed")
    if "consentReference" in record and not nonempty_text(record["consentReference"]):
        project.append("consentReference: invalid value")
    host = obj(record.get("hostCapabilities"))
    tiers = obj(record.get("tiers"))
    host_issues = issues["host"]
    host_issues.extend(shape_errors({"hostCapabilities": record.get("hostCapabilities", {}),
                                    "tiers": record.get("tiers", {})}))
    host_issues.extend(required(host, ("host", "supportedControls", "evidence"), "hostCapabilities."))
    if host.get("needsVerification"):
        host_issues.append("hostCapabilities: observed host change requires verification")
    if set(tiers) - set(TIERS):
        host_issues.append("tiers: only High, Medium and Low are supported")
    for tier in TIERS:
        host_issues.extend(required(obj(tiers.get(tier)), ("model", "reasoningEffort"), "tiers." + tier + "."))
    wake = obj(record.get("codexEventWake"))
    if is_codex_host(host.get("host")):
        wake_issues = issues["codexEventWake"]
        wake_issues.extend(shape_errors({"codexEventWake": record.get("codexEventWake", {})}))
        wake_issues.extend(required(wake, ("schemaVersion", "state", "mode"), "codexEventWake."))
        if wake.get("needsVerification"):
            wake_issues.append("codexEventWake: observed host change requires verification")
        if wake.get("state") == "pending_restart":
            wake_issues.append("codexEventWake: restart required")
            wake_issues.extend(required(wake, ("consentReference",), "codexEventWake."))
        if wake.get("state") == "pending_probe":
            wake_issues.append("codexEventWake: check effective feature flag")
        if wake.get("state") == "declined":
            wake_issues.extend(required(wake, ("declineReason",), "codexEventWake."))
        if wake.get("state") == "verified":
            wake_issues.extend(required(wake, ("hostVersion", "configScope", "evidence"), "codexEventWake."))
            if wake.get("mode") != "native":
                wake_issues.append("codexEventWake: verified state requires native mode")
        else:
            if wake.get("mode") != "bounded":
                wake_issues.append("codexEventWake: unverified state requires bounded mode")
            if not (wake.get("evidence") or wake.get("blocker") or wake.get("declineReason")):
                wake_issues.append("codexEventWake: record evidence or blocker")
    skills = obj(record.get("skillSetup"))
    skill_issues = issues["skills"]
    skill_issues.extend(shape_errors({"skillSetup": record.get("skillSetup", {})}))
    skill_issues.extend(required(skills, ("repository", "installationMethod", "installationLocation",
                                          "configurationPaths", "setupSkillOutcome"), "skillSetup."))
    if skills.get("allSkillsVerified") is not True:
        skill_issues.append("skillSetup.allSkillsVerified: must be true")
    for section, blockers in obj(record.get("sectionBlockers")).items():
        if section in issues and isinstance(blockers, list):
            issues[section].extend(str(x) for x in blockers)
    return {section: list(dict.fromkeys(errors)) for section, errors in issues.items() if errors}


def setup_errors(record, document_root, studio_root, project_root=None, require_complete=False):
    if not isinstance(record, dict):
        return ["Setup: expected JSON object"]
    return [error for errors in setup_issues(record, document_root, studio_root, project_root).values()
            for error in errors]


def generated_fields(record, document_root, studio_root, project_root=None):
    """Derive only information available from code or existing verified facts."""
    record = dict(record)
    if type(record.get("schemaVersion")) is int and record["schemaVersion"] > SCHEMA["schemaVersion"]:
        raise ValueError("Setup schema is newer than this Studio; preserve the record")
    record["schemaVersion"] = SCHEMA["schemaVersion"]
    record["policyVersion"] = POLICY
    if "verifiedAtUtc" in record and not matches(record["verifiedAtUtc"], "utc"):
        record.pop("verifiedAtUtc")
    for key, value in (("documentRoot", document_root), ("studioRoot", studio_root),
                       ("projectRoot", project_root)):
        if key not in record and value is not None:
            record[key] = str(Path(value).resolve())
    host = record.get("hostCapabilities")
    if isinstance(host, dict):
        record["hostCapabilities"] = merge(host, {"pythonRuntime": {
            "executable": sys.executable, "version": sys.version.split()[0]}})
    wake = record.get("codexEventWake")
    if isinstance(wake, dict) and wake.get("state") in LEGACY_WAKE_STATES:
        record["codexEventWake"] = merge(wake, {"schemaVersion": 1,
            "mode": "native" if wake["state"] == "verified" else "bounded"})
    if "sectionBlockers" not in record:
        # Retain actual legacy blockers. A project repair can reconcile them.
        old = record.get("blockers", [])
        groups = {}
        for blocker in old if isinstance(old, list) else []:
            if not nonempty_text(blocker):
                continue
            low = blocker.lower()
            if low.startswith("codexeventwake") or "pending codex setup" in low:
                group = "codexEventWake"
            elif low.startswith(("hostcapabilities", "tiers")):
                group = "host"
            elif low.startswith("skillsetup"):
                group = "skills"
            else:
                group = "project"
            groups.setdefault(group, []).append(blocker)
        record["sectionBlockers"] = groups
    return record


def update_record(store, studio_root, *, project_root=None, section=None,
                  observations=None, blockers=None, host_changed=False):
    """The sole locked writer, shared by SaveSetup and automatic migration."""
    path = store.root / "Setup.json"
    with store.lock(path, "save-setup"):
        is_new = not path.exists()
        previous = read(path, {})
        if not isinstance(previous, dict):
            raise ValueError("Existing Setup.json must be a JSON object; reconcile it first")
        updated = generated_fields(previous, store.root.parent, studio_root, project_root)
        if is_new:
            updated["initialSetupPending"] = True
        if host_changed:
            host = obj(updated.get("hostCapabilities"))
            updated["hostCapabilities"] = merge(host, {"needsVerification": True})
            if is_codex_host(host.get("host")) and isinstance(updated.get("codexEventWake"), dict):
                updated["codexEventWake"] = merge(updated["codexEventWake"], {"needsVerification": True})
        if section is not None:
            if section not in SECTIONS or not isinstance(observations, dict):
                raise ValueError("Supply a supported section and an observations object")
            errors = shape_errors(observations, SECTIONS[section], reject_unknown=True)
            if errors:
                raise ValueError("; ".join(errors))
            if blockers is not None and not matches(blockers, TEXTS):
                raise ValueError("blockers: expected nonempty strings")
            if not observations and blockers is None:
                raise ValueError("Supply observations or reported blockers")
            if section == "project":
                updated = merge(updated, observations)
                updated["studioRoot"] = str(studio_root.resolve())
                updated["documentRoot"] = str(store.root.parent.resolve())
            elif section == "host":
                old_host = obj(updated.get("hostCapabilities")).get("host")
                updated = merge(updated, observations)
                if "hostCapabilities" in observations and observations["hostCapabilities"].get("evidence"):
                    updated["hostCapabilities"]["needsVerification"] = False
                if set(obj(observations.get("tiers"))) == set(TIERS):
                    # A fully approved mapping replaces invalid tier names; retain
                    # unsupported historical entries outside the active mapping.
                    extra = {key: val for key, val in obj(updated.get("tiers")).items() if key not in TIERS}
                    if extra:
                        updated["historicalUnsupportedTiers"] = merge(
                            obj(updated.get("historicalUnsupportedTiers")), extra)
                        updated["tiers"] = {key: updated["tiers"][key] for key in TIERS}
                if old_host and old_host != obj(updated.get("hostCapabilities")).get("host"):
                    if isinstance(updated.get("codexEventWake"), dict):
                        updated["codexEventWake"]["needsVerification"] = True
            elif section == "skills":
                updated["skillSetup"] = merge(obj(updated.get("skillSetup")), observations)
            elif section == "codexEventWake":
                if observations.get("state") == "verified":
                    errors = required(observations, ("hostVersion", "configScope", "evidence"))
                    if errors or obj(observations.get("evidence")).get("wakeOnAgentMessages") is not True:
                        raise ValueError("Verified wake requires hostVersion, configScope and evidence.wakeOnAgentMessages=true from the feature check")
                updated["codexEventWake"] = merge(obj(updated.get("codexEventWake")), observations)
                if observations.get("state") in STATES:
                    updated["codexEventWake"]["needsVerification"] = False
                    for key in ("probeIds", "invokingRequest"):
                        updated["codexEventWake"].pop(key, None)
            elif section == "unity":
                supplied = dict(observations)
                verified = supplied.pop("verified", None)
                unity = merge(obj(updated.get("unitySetup")), supplied)
                if verified is not None:
                    unity["status"] = "complete" if verified else "incomplete"
                if unity.get("status") == "complete":
                    errors = required(unity, ("projectPath", "projectVersion", "consentReference",
                                              "components", "roleSynchronization"))
                    errors += required(obj(unity.get("components")), ("unityCli", "testFramework", "uloop"))
                    if errors or unity.get("blockers"):
                        raise ValueError("Incomplete Unity verification")
                updated["unitySetup"] = unity
            elif section == "finalization":
                if observations.get("verified") is not True or not observations.get("evidence"):
                    raise ValueError("Finalization requires actual verified outcome and evidence")
                if setup_issues(updated, store.root.parent, studio_root, project_root):
                    raise ValueError("Complete core setup before recording finalization")
                if blockers:
                    raise ValueError("Cannot record finalization with unresolved blockers")
                updated["initialSetupFinalization"] = dict(observations)
                updated["initialSetupPending"] = False
            if section not in ("unity", "finalization"):
                section_blockers = dict(obj(updated.get("sectionBlockers")))
                if blockers is not None:
                    section_blockers[section] = blockers
                updated["sectionBlockers"] = section_blockers
        updated = generated_fields(updated, store.root.parent, studio_root, project_root)
        issues = setup_issues(updated, store.root.parent, studio_root, project_root)
        updated["status"] = "incomplete" if issues else "complete"
        updated["blockers"] = [error for errors in issues.values() for error in errors]
        if updated != previous or not nonempty_text(updated.get("revision")) or (
                not issues and not matches(updated.get("verifiedAtUtc"), "utc")):
            updated["revision"] = new_id("setup")
            if not issues:
                updated["verifiedAtUtc"] = now()
            json.dumps(updated, allow_nan=False)
            atomic_write(path, updated)
        return updated, issues


def save_setup(store, data, studio_root):
    if set(data) - {"section", "observations", "blockers"}:
        raise ValueError("SaveSetup accepts section, observations and optional blockers only")
    if "section" not in data:
        raise ValueError("Missing setup section")
    record, _ = update_record(store, studio_root, section=data["section"],
                              observations=data.get("observations", {}), blockers=data.get("blockers"))
    return {"status": "ok", "recordPath": str(store.root / "Setup.json"),
            "revision": record["revision"], "setupStatus": record["status"]}


def readiness(store, studio_root, project_root, host_changed=False):
    path = store.root / "Setup.json"
    if not path.exists():
        return {"action": "SETUP_REQUIRED", "guide": "Execute to install Setup.md"}
    try:
        record, issues = update_record(store, studio_root, project_root=project_root, host_changed=host_changed)
    except (OSError, ValueError) as exc:
        return {"action": "SETUP_REQUIRED", "guide":
                "Stop and reconcile the existing Setup.json without overwriting it: " + str(exc)}
    finalization_pending = record.get("initialSetupPending") is True
    if not issues and not finalization_pending:
        return {"action": "READY"}
    instructions = [f"Execute to install {GUIDES[section]}" for section in issues]
    if finalization_pending:
        instructions.append("After core setup verifies, follow Setup.md sections 2–4 only to finish initial setup. Do not repeat completed core stages.")
    if len(instructions) > 1:
        instructions = [f"Step {i}: {instruction}" for i, instruction in enumerate(instructions, 1)]
    return {"action": "SETUP_REQUIRED", "guide": "\n".join(instructions)}
