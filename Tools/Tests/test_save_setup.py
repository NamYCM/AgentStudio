"""Exercise the Setup writer without performing any real setup."""
import concurrent.futures
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

STUDIO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STUDIO / "Tools/Core"))
from json_store import atomic_write, read
from workflow_engine import Engine


class SaveSetupTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.project = Path(directory.name).resolve()
        self.root = self.project / "AgentWorkspace"
        self.engine = Engine(self.root)
        self.path = self.root / "Studio/Setup.json"

    def save(self, patch):
        return self.engine.run("save_setup", patch)

    def gate(self):
        return self.engine.run("get_setup_guide_if_necessary", {"projectRoot": str(self.project)})

    def complete(self):
        return {
            "schemaVersion": 1, "policyVersion": "agent-tiers-skills-v2",
            "revision": "agent-supplied-1", "verifiedAtUtc": "2026-12-02T08:00:00Z",
            "consentReference": "owner-confirmation", "projectRoot": str(self.project),
            "studioRoot": str(STUDIO), "documentRoot": str(self.root),
            "tiers": {key: {"model": "test-model", "reasoningEffort": "medium"}
                      for key in ("High", "Medium", "Low")},
            "hostCapabilities": {"host": "test", "supportedControls": ["spawn", "wait"],
                                 "evidence": "verified in fixture"},
            "skillSetup": {"repository": "test-repo", "installationMethod": "test-method",
                           "installationLocation": "test-path", "installedRevision": None,
                           "allSkillsVerified": True, "configurationPaths": {"tracker": "tracker.md"},
                           "setupSkillOutcome": "verified in fixture"},
            "status": "complete", "blockers": [],
        }

    def test_complete_creation_preserves_all_supplied_metadata(self):
        fixture = self.complete()
        result = self.save(fixture)
        self.assertEqual(read(self.path), fixture)
        self.assertEqual(result["revision"], fixture["revision"])
        self.assertEqual(result["setupStatus"], "complete")
        self.assertEqual(result["recordPath"], str(self.path))
        self.assertEqual(self.gate()["action"], "READY")
        self.assertEqual(list(self.engine.store.locks.glob("*.json")), [])

    def test_partial_update_preserves_other_values(self):
        self.save(self.complete())
        self.save({"tiers": {"Medium": {"model": "new-model"}}})
        expected = self.complete()
        expected["tiers"]["Medium"]["model"] = "new-model"
        self.assertEqual(read(self.path), expected)

    def test_legacy_unknown_fields_preserved_but_new_unknowns_rejected(self):
        old = self.complete()
        old["historicalInstallation"] = {"oldRevision": "123"}
        old["tiers"]["Medium"]["historicalDetail"] = "retained"
        atomic_write(self.path, old)
        self.save({"tiers": {"Medium": {"model": "new"}}})
        expected = old
        expected["tiers"]["Medium"]["model"] = "new"
        self.assertEqual(read(self.path), expected)
        before = self.path.read_bytes()
        for patch in ({"unknown": "x"}, {"tiers": {"Medium": {"newField": "x"}}},
                      {"tiers": {"Extra": {"model": "x"}}},
                      {"hostCapabilities": {"typo": "x"}}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                self.save(patch)
            self.assertEqual(self.path.read_bytes(), before)

    def test_invalid_type_or_missing_complete_fields_rejected(self):
        self.assertEqual(self.gate()["action"], "SETUP_REQUIRED")
        for patch in ({"status": "complete"}, {"status": "invalid"}, {"schemaVersion": True},
                      {"status": "incomplete", "tiers": []},
                      {"status": "incomplete", "verifiedAtUtc": "yesterday"},
                      {"status": "incomplete", "documentRoot": "relative"},
                      {"status": "incomplete", "skillSetup": {"allSkillsVerified": "true"}}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                self.save(patch)
            self.assertFalse(self.path.exists())
        self.save(self.complete())
        before = self.path.read_bytes()
        for patch in ({"skillSetup": {"allSkillsVerified": False}},
                      {"tiers": {"High": {"model": ""}}},
                      {"documentRoot": str(self.project / "other")}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                self.save(patch)
            self.assertEqual(self.path.read_bytes(), before)

    def test_incomplete_codex_then_complete(self):
        self.save({"status": "incomplete", "revision": "pending",
                   "codexEventWake": {"schemaVersion": 1, "mode": "bounded", "state": "pending_restart",
                                      "hostVersion": "1", "configScope": "user",
                                      "consentReference": "approved"}})
        self.assertEqual(self.gate()["action"], "SETUP_REQUIRED")
        self.save({"codexEventWake": {"state": "pending_probe", "probeIds": ["worker-a", "worker-b"],
                                      "invokingRequest": "test request"}})
        with self.assertRaises(ValueError):
            self.save(self.complete())
        with self.assertRaises(ValueError):
            self.save({"codexEventWake": {"mode": "native"}})
        self.save({"codexEventWake": {"mode": "native", "state": "verified",
                                      "evidence": {"automaticWake": True}}})
        fixture = self.complete()
        fixture["hostCapabilities"]["host"] = "Codex"
        self.save(fixture)
        self.assertEqual(self.gate()["action"], "READY")
        self.assertEqual(read(self.path)["codexEventWake"]["probeIds"], ["worker-a", "worker-b"])

    def test_unity_status_is_independent(self):
        self.save(self.complete())
        self.save({"unitySetup": {"status": "incomplete", "projectPath": str(self.project),
                                  "projectVersion": "2022.3", "blockers": ["Editor unavailable"],
                                  "components": {"unityCli": {"available": False}}}})
        self.assertEqual(read(self.path)["status"], "complete")
        self.assertEqual(self.gate()["action"], "READY")

    def test_corrupt_existing_record_not_overwritten(self):
        self.path.parent.mkdir(parents=True)
        self.path.write_text("{bad json", encoding="utf-8")
        before = self.path.read_bytes()
        self.assertEqual(self.gate()["action"], "SETUP_REQUIRED")
        with self.assertRaises(ValueError):
            self.save(self.complete())
        self.assertEqual(self.path.read_bytes(), before)

    def test_gate_shares_schema_validation(self):
        fixture = self.complete()
        fixture["tiers"]["High"]["model"] = 123
        atomic_write(self.path, fixture)
        self.assertEqual(self.gate()["action"], "SETUP_REQUIRED")
        with self.assertRaises(ValueError):
            self.save({"revision": "new"})
        self.save({"tiers": {"High": {"model": "correct"}}})
        self.assertEqual(self.gate()["action"], "READY")

    def test_concurrent_patches_preserve_all_changes(self):
        self.save(self.complete())
        patches = [{"tiers": {"High": {"model": "high"}}},
                   {"tiers": {"Medium": {"model": "medium"}}},
                   {"tiers": {"Low": {"model": "low"}}},
                   {"skillSetup": {"configurationPaths": {"domain": "domain.md"}}}]
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(self.save, patches))
        final = read(self.path)
        for tier in ("High", "Medium", "Low"):
            self.assertEqual(final["tiers"][tier]["model"], tier.lower())
        self.assertEqual(final["skillSetup"]["configurationPaths"],
                         {"tracker": "tracker.md", "domain": "domain.md"})
        self.assertEqual(list(self.engine.store.locks.glob("*.json")), [])

    def test_cli_json_output(self):
        args = [sys.executable, "-B", str(STUDIO / "Tools/save_setup.py"),
                "--document-root", str(self.root)]
        good = subprocess.run(args, input=json.dumps(self.complete()).encode(), capture_output=True)
        self.assertEqual(good.returncode, 0, good.stderr)
        self.assertEqual(json.loads(good.stdout)["status"], "ok")
        bad = subprocess.run(args, input=b'{"invalid": 1}', capture_output=True)
        self.assertNotEqual(bad.returncode, 0)
        self.assertEqual(json.loads(bad.stdout)["status"], "error")


if __name__ == "__main__":
    unittest.main()
