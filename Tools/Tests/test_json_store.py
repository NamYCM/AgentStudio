"""Regression coverage for cross-platform exclusive lock acquisition."""
import errno
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

STUDIO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STUDIO / "Tools/Core"))
import json_store


class LockTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.store = json_store.Store(directory.name)
        self.target = self.store.root / "Setup.json"

    def test_windows_transient_access_denied_retries_exclusive_open(self):
        original = json_store.os.open
        attempts = []

        def transient(path, flags, mode):
            attempts.append(path)
            if len(attempts) == 1:
                raise PermissionError(errno.EACCES, "delete pending")
            return original(path, flags, mode)

        with patch.object(json_store, "_WINDOWS", True), \
                patch.object(json_store.os, "open", side_effect=transient), \
                patch.object(json_store.time, "sleep") as sleep:
            with self.store.lock(self.target, "test"):
                self.assertEqual(len(list(self.store.locks.glob("*.json"))), 1)
            sleep.assert_called_once_with(0.1)
        self.assertEqual(len(attempts), 2)
        self.assertEqual(list(self.store.locks.glob("*.json")), [])

    def test_persistent_windows_permission_error_is_not_swallowed(self):
        with patch.object(json_store, "_WINDOWS", True), \
                patch.object(json_store.os, "open",
                             side_effect=PermissionError(errno.EACCES, "access denied")), \
                patch.object(json_store.time, "monotonic", side_effect=[0, 0.1, 1]), \
                patch.object(json_store.time, "sleep") as sleep:
            with self.assertRaises(PermissionError):
                with self.store.lock(self.target, "test", timeout=1):
                    self.fail("Lock must not be granted without exclusive open")
            sleep.assert_called_once_with(0.1)
        self.assertEqual(list(self.store.locks.glob("*.json")), [])

    def test_non_windows_permission_error_fails_immediately(self):
        with patch.object(json_store, "_WINDOWS", False), \
                patch.object(json_store.os, "open",
                             side_effect=PermissionError(errno.EACCES, "access denied")), \
                patch.object(json_store.time, "sleep") as sleep:
            with self.assertRaises(PermissionError):
                with self.store.lock(self.target, "test"):
                    self.fail("Lock must not be granted without exclusive open")
            sleep.assert_not_called()

    def test_existing_lock_still_times_out_without_removing_it(self):
        with self.store.lock(self.target, "first"):
            with self.assertRaises(TimeoutError):
                with self.store.lock(self.target, "second", timeout=0):
                    self.fail("Lock already owned")
            self.assertEqual(len(list(self.store.locks.glob("*.json"))), 1)
        self.assertEqual(list(self.store.locks.glob("*.json")), [])


if __name__ == "__main__":
    unittest.main()
