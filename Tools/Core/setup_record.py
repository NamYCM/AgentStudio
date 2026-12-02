"""Setup.json contract shared by its writer and readiness check."""
from datetime import datetime, timedelta
import json
from pathlib import Path

from json_store import atomic_write, read

TIERS = ("High", "Medium", "Low")
POLICY = "agent-tiers-skills-v2"
STATES = ("verified", "declined", "unsupported", "pending_restart", "pending_probe", "failed")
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
    "hostCapabilities": {"host": TEXT, "supportedControls": EVIDENCE, "evidence": EVIDENCE},
    "skillSetup": {
        "repository": TEXT, "installationMethod": TEXT, "installationLocation": TEXT,
        "installedRevision": OPTIONAL_TEXT, "allSkillsVerified": bool,
        "configurationPaths": PATHS, "setupSkillOutcome": EVIDENCE,
    },
    "codexEventWake": {
        "schemaVersion": 1, "hostVersion": TEXT, "configScope": TEXT,
        "consentReference": TEXT, "declineReason": TEXT, "mode": ("native", "bounded"),
        "state": STATES, "evidence": EVIDENCE, "blocker": TEXT,
        "probeIds": TEXTS, "invokingRequest": EVIDENCE,
    },
    "unitySetup": {
        "projectPath": "path", "projectVersion": TEXT, "consentReference": TEXT,
        "components": {"unityCli": EVIDENCE, "testFramework": EVIDENCE, "uloop": EVIDENCE},
        "roleSynchronization": EVIDENCE, "blockers": TEXTS, "status": ("complete", "incomplete"),
    },
    "status": ("complete", "incomplete"),
    "blockers": TEXTS,
}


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


def setup_errors(record, document_root, studio_root, project_root=None, require_complete=False):
    """Validate stored known fields; preserve existing historical unknown fields."""
    errors = shape_errors(record)
    if errors:
        return errors
    # Exactly three named tiers are allowed, even in a legacy stored record.
    if set(record.get("tiers", {})) - set(TIERS):
        errors.append("tiers: only High, Medium and Low are supported")
    if "status" not in record:
        errors.append("status: required")
    for key, expected in (("documentRoot", document_root), ("studioRoot", studio_root),
                          ("projectRoot", project_root)):
        if key in record and expected is not None and Path(record[key]).resolve() != Path(expected).resolve():
            errors.append("Root changed: " + key)
    wake = record.get("codexEventWake", {})
    if wake.get("mode") == "native" and wake.get("state") != "verified":
        errors.append("codexEventWake: native mode requires verified state")
    if wake.get("state") == "verified" and wake.get("mode") != "native":
        errors.append("codexEventWake: verified state requires native mode")
    if require_complete and record.get("status") != "complete":
        errors.append("Missing or incomplete Setup record")
    if record.get("status") != "complete":
        return errors
    errors += required(record, ("schemaVersion", "policyVersion", "revision", "verifiedAtUtc",
                                "consentReference", "projectRoot", "studioRoot", "documentRoot",
                                "tiers", "hostCapabilities", "skillSetup"))
    for tier in TIERS:
        errors += required(record.get("tiers", {}).get(tier, {}), ("model", "reasoningEffort"),
                           "tiers." + tier + ".")
    host = record.get("hostCapabilities", {})
    errors += required(host, ("host", "supportedControls", "evidence"), "hostCapabilities.")
    skills = record.get("skillSetup", {})
    errors += required(skills, ("repository", "installationMethod", "installationLocation",
                                "configurationPaths", "setupSkillOutcome"), "skillSetup.")
    if skills.get("allSkillsVerified") is not True:
        errors.append("skillSetup.allSkillsVerified: must be true for complete setup")
    if wake.get("state") in {"pending_restart", "pending_probe"}:
        errors.append("Pending Codex setup")
    if wake or host.get("host", "").lower() == "codex":
        errors += required(wake, ("schemaVersion", "state", "mode"), "codexEventWake.")
        if not (wake.get("consentReference") or wake.get("declineReason")):
            errors.append("codexEventWake: consent reference or decline reason required")
        if wake.get("state") == "verified":
            errors += required(wake, ("hostVersion", "configScope", "evidence"), "codexEventWake.")
        elif not (wake.get("evidence") or wake.get("blocker") or wake.get("declineReason")):
            errors.append("codexEventWake: record evidence or blocker")
    return errors


def save_setup(store, patch, studio_root):
    if not patch:
        raise ValueError("Supply a nonempty Setup.json patch")
    errors = shape_errors(patch, reject_unknown=True)
    if errors:
        raise ValueError("; ".join(errors))
    path = store.root / "Setup.json"
    # Lock across read, merge, validation and replacement, not just write.
    with store.lock(path, "save-setup"):
        previous = read(path, {})
        if not isinstance(previous, dict):
            raise ValueError("Existing Setup.json must be a JSON object; reconcile it first")
        updated = merge(previous, patch)
        errors = setup_errors(updated, store.root.parent, studio_root)
        if errors:
            raise ValueError("; ".join(errors))
        # Reject nonstandard JSON values before the atomic write.
        json.dumps(updated, allow_nan=False)
        atomic_write(path, updated)
    return {"status": "ok", "recordPath": str(path), "revision": updated.get("revision"),
            "setupStatus": updated["status"]}
