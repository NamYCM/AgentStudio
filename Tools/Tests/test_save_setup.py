"""Setup repair and migration tests without real host setup."""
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
from setup_record import is_codex_host


class SaveSetupTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.project = Path(directory.name).resolve()
        self.root = self.project / "AgentWorkspace"
        self.engine = Engine(self.root)
        self.path = self.root / "Studio/Setup.json"

    def save(self, section, observations, **kw):
        return self.engine.run("save_setup", {"section": section, "observations": observations, **kw})

    def gate(self, **kw):
        return self.engine.run("get_setup_guide_if_necessary", {"projectRoot": str(self.project), **kw})

    def project_setup(self):
        self.save("project", {"projectRoot": str(self.project), "consentReference": "approved"})

    def host_setup(self, host="test"):
        self.save("host", {"hostCapabilities": {"host": host, "supportedControls": ["spawn", "wait"],
                                                 "evidence": "fixture evidence"},
                           "tiers": {tier: {"model": "model", "reasoningEffort": "medium"}
                                     for tier in ("High", "Medium", "Low")}})

    def skills_setup(self):
        self.save("skills", {"repository": "repo", "installationMethod": "test",
                             "installationLocation": "test", "allSkillsVerified": True,
                             "configurationPaths": {"tracker": "tracker.md"}, "setupSkillOutcome": "verified"})

    def complete(self, host="test"):
        self.project_setup()
        self.host_setup(host)
        self.skills_setup()
        if not is_codex_host(host):
            self.finalize()

    def finalize(self):
        self.save("finalization", {"verified": True, "evidence": "non-Git test project; Unity not applicable"})

    def test_initial_setup_requires_finalization(self):
        self.project_setup()
        self.host_setup()
        self.skills_setup()
        self.assertIn("sections 2–4", self.gate()["guide"])
        self.finalize()
        self.assertEqual(self.gate()["action"], "READY")

    def test_new_project_full_guide(self):
        self.assertEqual(self.gate()["guide"], "Execute to install Setup.md")
        self.assertFalse(self.path.exists())

    def test_generated_metadata_and_complete(self):
        self.complete()
        record = read(self.path)
        self.assertEqual(record["schemaVersion"], 1)
        self.assertEqual(record["status"], "complete")
        self.assertTrue(record["revision"])
        self.assertTrue(record["verifiedAtUtc"])
        self.assertEqual(self.gate()["action"], "READY")
        self.assertEqual(read(self.path), record)

    def test_missing_codex_field_only_returns_codex_guide(self):
        self.complete("Codex")
        output = self.gate()
        self.assertIn("Extensions/Codex/ActiveWakeOnAgentMessages.md", output["guide"])
        self.assertNotIn("Setup/Skills.md", output["guide"])
        self.assertNotIn("Setup/HostConfiguration.md", output["guide"])
        self.save("codexEventWake", {"state": "declined", "declineReason": "owner declined"})
        self.finalize()
        self.assertEqual(self.gate()["action"], "READY")
        self.assertEqual(read(self.path)["codexEventWake"]["mode"], "bounded")

    def test_multiple_issues_and_independent_repairs(self):
        self.complete("Codex")
        record = read(self.path)
        del record["tiers"]["Medium"]["model"]
        record["skillSetup"]["allSkillsVerified"] = False
        record["historicalInstallation"] = {"revision": "old"}
        atomic_write(self.path, record)
        guide = self.gate()["guide"]
        self.assertEqual(guide, "Step 1: Execute to install Setup/HostConfiguration.md\n"
                                "Step 2: Execute to install Extensions/Codex/ActiveWakeOnAgentMessages.md\n"
                                "Step 3: Execute to install Setup/Skills.md\n"
                                "Step 4: After core setup verifies, follow Setup.md sections 2–4 only to finish initial setup. Do not repeat completed core stages.")
        self.save("host", {"tiers": {"Medium": {"model": "updated"}}})
        record = read(self.path)
        self.assertEqual(record["status"], "incomplete")
        self.assertEqual(record["historicalInstallation"], {"revision": "old"})
        self.assertNotIn("Setup/HostConfiguration.md", self.gate()["guide"])
        self.skills_setup()
        self.save("codexEventWake", {"state": "unsupported", "declineReason": "unsupported",
                                    "blocker": "feature absent"})
        self.finalize()
        self.assertEqual(self.gate()["action"], "READY")

    def test_automatic_metadata_migration(self):
        self.complete()
        record = read(self.path)
        for field in ("schemaVersion", "revision", "verifiedAtUtc", "policyVersion", "documentRoot"):
            record.pop(field)
        record["legacy"] = {"retained": True}
        atomic_write(self.path, record)
        self.assertEqual(self.gate()["action"], "READY")
        migrated = read(self.path)
        self.assertEqual(migrated["legacy"], {"retained": True})
        self.assertEqual(migrated["documentRoot"], str(self.root))
        self.assertTrue(migrated["revision"])

    def test_legacy_record_without_codex_field_only_repairs_wake(self):
        self.complete()
        record = read(self.path)
        record["hostCapabilities"]["host"] = "Codex"
        record.pop("initialSetupPending")
        record.pop("initialSetupFinalization")
        atomic_write(self.path, record)
        self.assertEqual(self.gate()["guide"], "Execute to install Extensions/Codex/ActiveWakeOnAgentMessages.md")
        self.save("codexEventWake", {"state": "declined", "declineReason": "owner declined"})
        self.assertEqual(self.gate()["action"], "READY")

    def test_compact_ordered_repair_guide(self):
        self.complete()
        record = read(self.path)
        record["hostCapabilities"]["host"] = "Codex CLI"
        record["skillSetup"]["allSkillsVerified"] = False
        atomic_write(self.path, record)
        output = self.gate()
        self.assertEqual(output["action"], "SETUP_REQUIRED")
        self.assertEqual(output["guide"],
                         "Step 1: Execute to install Extensions/Codex/ActiveWakeOnAgentMessages.md\n"
                         "Step 2: Execute to install Setup/Skills.md")
        record = read(self.path)
        self.assertTrue(any("codexEventWake.schemaVersion" in error for error in record["blockers"]))
        self.assertIn("skillSetup.allSkillsVerified: must be true", record["blockers"])
        self.skills_setup()
        self.assertEqual(self.gate()["guide"], "Execute to install Extensions/Codex/ActiveWakeOnAgentMessages.md")

    def test_codex_host_detection(self):
        for host in ("Codex", "Codex CLI", "OpenAI Codex App", "CODEX IDE"):
            with self.subTest(host=host):
                self.assertTrue(is_codex_host(host))
        for host in ("Claude Code", "test", "", None, 123, {"host": "Codex"}):
            with self.subTest(host=host):
                self.assertFalse(is_codex_host(host))

    def test_legacy_codex_host_names_require_wake_repair(self):
        self.complete()
        original = read(self.path)
        for host in ("Codex CLI", "OpenAI Codex App", "CODEX IDE"):
            with self.subTest(host=host):
                record = dict(original)
                record["hostCapabilities"] = {**original["hostCapabilities"], "host": host}
                atomic_write(self.path, record)
                output = self.gate()
                self.assertEqual(output["action"], "SETUP_REQUIRED")
                self.assertIn("Extensions/Codex/ActiveWakeOnAgentMessages.md", output["guide"])
                self.assertNotIn("Setup/HostConfiguration.md", output["guide"])
                self.assertNotIn("Setup/Skills.md", output["guide"])
                self.save("codexEventWake", {"state": "verified", "hostVersion": "1",
                          "configScope": "user", "consentReference": "approved",
                          "evidence": {"wakeOnAgentMessages": True}})
                self.assertEqual(self.gate()["action"], "READY")
                self.assertEqual(read(self.path)["hostCapabilities"]["host"], host)
                output = self.gate(hostControlsChanged=True)
                self.assertEqual(output["action"], "SETUP_REQUIRED")
                self.assertIn("Extensions/Codex/ActiveWakeOnAgentMessages.md", output["guide"])
                self.assertTrue(read(self.path)["codexEventWake"]["needsVerification"])

    def test_pre_enabled_flag_repairs_legacy_pending_probe(self):
        self.complete()
        record = read(self.path)
        record["hostCapabilities"]["host"] = "Codex CLI"
        record["codexEventWake"] = {"state": "pending_probe", "probeIds": ["old-a", "old-b"],
                                    "invokingRequest": "old request"}
        atomic_write(self.path, record)
        self.assertEqual(self.gate()["guide"],
                         "Execute to install Extensions/Codex/ActiveWakeOnAgentMessages.md")
        self.save("codexEventWake", {"state": "verified", "hostVersion": "1",
                                    "configScope": "user",
                                    "evidence": {"wakeOnAgentMessages": True}}, blockers=[])
        self.assertEqual(self.gate()["action"], "READY")
        wake = read(self.path)["codexEventWake"]
        self.assertEqual(wake["mode"], "native")
        self.assertNotIn("probeIds", wake)
        self.assertNotIn("invokingRequest", wake)
        self.assertNotIn("consentReference", wake)

    def test_reject_new_probe_and_false_flag(self):
        self.complete("Codex")
        with self.assertRaises(ValueError):
            self.save("codexEventWake", {"state": "pending_probe"})
        with self.assertRaises(ValueError):
            self.save("codexEventWake", {"state": "verified", "hostVersion": "1",
                                        "configScope": "user",
                                        "evidence": {"wakeOnAgentMessages": False}})

    def test_pending_and_verified_codex(self):
        self.complete("Codex")
        self.save("codexEventWake", {"state": "pending_restart", "consentReference": "approved",
                                    "hostVersion": "1", "configScope": "user"})
        self.assertEqual(self.gate()["action"], "SETUP_REQUIRED")
        with self.assertRaises(ValueError):
            self.save("codexEventWake", {"state": "verified"})
        self.save("codexEventWake", {"state": "verified", "hostVersion": "1", "configScope": "user",
                                    "evidence": {"wakeOnAgentMessages": True}})
        self.assertEqual(read(self.path)["codexEventWake"]["mode"], "native")
        self.finalize()
        self.assertEqual(self.gate()["action"], "READY")
        self.assertIn("Setup/HostConfiguration.md", self.gate(hostControlsChanged=True)["guide"])
        self.assertIn("Extensions/Codex/ActiveWakeOnAgentMessages.md", self.gate()["guide"])

    def test_corrupt_record_preserved(self):
        self.path.parent.mkdir(parents=True)
        self.path.write_text("{bad json", encoding="utf-8")
        before = self.path.read_bytes()
        self.assertIn("without overwriting", self.gate()["guide"])
        with self.assertRaises(ValueError):
            self.project_setup()
        self.assertEqual(self.path.read_bytes(), before)

    def test_invalid_and_unknown_input_rejected(self):
        self.complete()
        before = self.path.read_bytes()
        for observations in ({"unknown": True}, {"tiers": {"Extra": {"model": "x"}}},
                             {"tiers": {"Medium": {"model": 123}}}):
            with self.assertRaises(ValueError):
                self.save("host", observations)
            self.assertEqual(self.path.read_bytes(), before)

    def test_concurrent_repairs(self):
        self.complete()
        def patch(tier):
            self.save("host", {"tiers": {tier: {"model": tier}}})
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(patch, ("High", "Medium", "Low")))
        record = read(self.path)
        self.assertEqual([record["tiers"][t]["model"] for t in ("High", "Medium", "Low")],
                         ["High", "Medium", "Low"])

    def test_unity_independent(self):
        self.complete()
        self.save("unity", {"projectPath": str(self.project), "verified": False,
                            "blockers": ["Editor unavailable"]})
        self.assertEqual(read(self.path)["unitySetup"]["status"], "incomplete")
        self.assertEqual(self.gate()["action"], "READY")

    def test_cli(self):
        args = [sys.executable, "-B", str(STUDIO / "Tools/save_setup.py"), "--document-root", str(self.root)]
        data = {"section": "project", "observations": {"projectRoot": str(self.project),
                                                       "consentReference": "approved"}}
        result = subprocess.run(args, input=json.dumps(data).encode(), capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {"NextAction": "Core setup incomplete. Execute the next step of the guide."})


if __name__ == "__main__":
    unittest.main()
