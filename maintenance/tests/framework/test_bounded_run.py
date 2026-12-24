"""Tests for definition-of-done/scripts/bounded_run.py. Run only on request."""

from __future__ import annotations

import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[3]
RUN = runpy.run_path(str(ROOT / "framework/skills/definition-of-done/scripts/bounded_run.py"))["run_bounded"]


class BoundedRunTest(unittest.TestCase):
    def test_timeout_captures_output_and_fails(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            command = [sys.executable, "-c", "import time; print('started', flush=True); time.sleep(30)"]
            result = RUN(command, Path(folder), timeout=0.5)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("started", result.stdout)
            self.assertIn("TIMEOUT", result.stderr)

    def test_timeout_stops_child_without_stopping_unrelated_process(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            marker = root / "child-finished"
            unrelated = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
            self.addCleanup(unrelated.wait, timeout=5)
            self.addCleanup(unrelated.kill)
            child = "import pathlib,time; time.sleep(2); pathlib.Path(%r).write_text('alive')" % str(marker)
            parent = "import subprocess,sys,time; subprocess.Popen([sys.executable,'-c',%r]); time.sleep(30)" % child
            result = RUN([sys.executable, "-c", parent], root, timeout=0.5)
            self.assertIn("TIMEOUT", result.stderr)
            self.assertIsNone(unrelated.poll())
            time.sleep(2.5)
            self.assertFalse(marker.exists())

    @unittest.skipIf(os.name == "nt", "POSIX process group check")
    def test_successful_parent_does_not_leave_its_child_running(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            marker = root / "child-finished"
            child = "import pathlib,time; time.sleep(2); pathlib.Path(%r).write_text('alive')" % str(marker)
            parent = "import subprocess,sys; subprocess.Popen([sys.executable,'-c',%r])" % child
            result = RUN([sys.executable, "-c", parent], root, timeout=5)
            self.assertEqual(result.returncode, 0, result.stderr)
            time.sleep(2.5)
            self.assertFalse(marker.exists())

    def test_timeout_cannot_exceed_fifteen_minutes(self) -> None:
        with self.assertRaises(ValueError):
            RUN([sys.executable, "-c", "pass"], Path.cwd(), timeout=901)


if __name__ == "__main__":
    unittest.main()
