"""Exercise target-project environment readiness with temporary project directories."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENVIRONMENT = ROOT / "framework/standards/shared/tools/check_environment.py"
LAYOUT = ROOT / "framework/standards/shared/tools/check_project_layout.py"


class EnvironmentChecks(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name) / "project"
        self.project.mkdir()

    def run_check(self, *options: str) -> tuple[int, dict]:
        result = subprocess.run([sys.executable, str(ENVIRONMENT), str(self.project),
                                 *options, "--json"], capture_output=True, text=True)
        self.assertFalse(result.stderr, result.stderr)
        return result.returncode, json.loads(result.stdout)

    def test_local_project_does_not_require_git(self) -> None:
        code, report = self.run_check("--workflow", "local")
        self.assertEqual(code, 2)
        self.assertEqual(report["status"], "NOT_VERIFIED")
        self.assertFalse(any(item["check"] == "git" for item in report["checks"]))

    def test_missing_required_tool_is_not_verified(self) -> None:
        code, report = self.run_check("--require-tool", "missing-test-executable-xyz")
        self.assertEqual(code, 2)
        self.assertEqual(report["status"], "NOT_VERIFIED")

    def test_selected_project_paths_are_verified(self) -> None:
        self.assertEqual(self.run_check("--require-path", "standards/AGENTS.md")[0], 2)
        (self.project / "standards").mkdir()
        (self.project / "standards/AGENTS.md").write_text("# Agent\n")
        self.assertEqual(self.run_check("--require-path", "standards/AGENTS.md")[0], 0)

    def test_unsafe_paths_are_rejected(self) -> None:
        self.assertEqual(self.run_check("--require-path", "../outside")[0], 1)
        self.assertEqual(self.run_check("--require-path", "/tmp/outside")[0], 1)

    @unittest.skipUnless(shutil.which("git"), "Git CLI is unavailable")
    def test_git_requires_a_real_working_tree(self) -> None:
        self.assertEqual(self.run_check("--workflow", "git")[0], 2)
        subprocess.run(["git", "init", "-q", str(self.project)], check=True)
        self.assertEqual(self.run_check("--workflow", "git")[0], 0)

    @unittest.skipUnless(shutil.which("git"), "Git CLI is unavailable")
    def test_ci_requires_a_selected_configuration_file(self) -> None:
        subprocess.run(["git", "init", "-q", str(self.project)], check=True)
        self.assertEqual(self.run_check("--workflow", "git-ci")[0], 2)
        (self.project / "ci").mkdir()
        (self.project / "ci/pipeline.yml").write_text("fixture\n")
        code, report = self.run_check("--workflow", "git-ci", "--ci-config", "ci/pipeline.yml")
        self.assertEqual(code, 0)
        self.assertIn("CI execution not verified", report["checks"][-1]["detail"])

    def test_optional_write_check_leaves_no_files(self) -> None:
        self.assertEqual(self.run_check("--check-write")[0], 0)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_layout_requires_its_selected_helper(self) -> None:
        selected = self.project / "standards/shared/tools"
        selected.mkdir(parents=True)
        shutil.copy2(ENVIRONMENT, selected / "check_environment.py")
        command = [sys.executable, str(selected / "check_environment.py"), str(self.project),
                   "--check-layout", "--json"]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 2, result.stdout)
        shutil.copy2(LAYOUT, selected / "check_project_layout.py")
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout)
        (self.project / "private.log").write_text("fixture\n")
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1, result.stdout)
