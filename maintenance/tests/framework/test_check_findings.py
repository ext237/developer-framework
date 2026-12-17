"""Tests for the security findings checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the checker accepts a complete finding, and finds each missing proof, each status without
its evidence, and each path that does not exist. The checker is
framework/skills/security-review/scripts/check_findings.py.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_findings.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "framework" / "skills" / "security-review" / "scripts" / "check_findings.py"
TEMPLATE = ROOT / "framework" / "skills" / "security-review" / "assets" / "security-findings-template.md"

GOOD = {
    "Severity": "Blocking",
    "Impact": "High",
    "Place": "`src/api.py:2`",
    "Attacker": "A logged-in user who does not own the task.",
    "Trust boundary": "The owner check of close_task.",
    "Proof test": "`tests/security/test_api.py::test_close_by_other_user`",
    "Fails on": "4f1c2a7",
    "Proposed fix": "Compare the task owner with the user of the session.",
    "Key": "src/api.py / close_task / Authorization",
    "Status": "Reported",
    "Validator note": "Not validated",
    "Evidence": "None",
    "Owner decision": "None",
    "Passes on": "None",
}


class FindingsTest(unittest.TestCase):
    """Each test writes one findings file in a temporary project, then runs the checker on it."""

    def setUp(self) -> None:
        self.project = Path(os.path.realpath(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, self.project, True)
        (self.project / "src").mkdir()
        (self.project / "src" / "api.py").write_text("def close_task(task, user):\n    task.status = 'closed'\n", encoding="utf-8")
        (self.project / "tests" / "security").mkdir(parents=True)
        (self.project / "tests" / "security" / "test_api.py").write_text("def test_close_by_other_user(): pass\n", encoding="utf-8")

    # Write a findings file with one finding, run the checker, and return the exit code and the output.
    def check(self, **changes: str) -> tuple[int, str]:
        fields = {**GOOD, **changes}
        body = "\n".join(f"**{name}:** {value}" for name, value in fields.items() if value is not None)
        path = self.project / "security-findings.md"
        path.write_text(f"# Security findings: DEMO-001\n\n## S1 Close another user's task\n\n{body}\n\n## Ideas not proved\n\nNone.\n",
                        encoding="utf-8")
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(path), "--root", str(self.project)],
                                capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_complete_finding_passes(self) -> None:
        code, output = self.check()
        self.assertEqual(code, 0, output)
        self.assertIn("1 findings; 0 problems", output)

    def test_finding_without_proof_fails(self) -> None:
        code, output = self.check(**{"Proof test": "[tests/security/x.py::test]", "Attacker": ""})
        self.assertEqual(code, 1, output)
        self.assertIn("S1: no Proof test", output)
        self.assertIn("S1: no Attacker", output)

    def test_paths_must_exist(self) -> None:
        code, output = self.check(**{"Place": "`src/api.py:9`", "Proof test": "`tests/security/test_missing.py::test_x`"})
        self.assertIn("Place line 9 is after the end", output)
        self.assertIn("Proof test file tests/security/test_missing.py is not a file in the project", output)

    def test_rejection_needs_evidence(self) -> None:
        code, output = self.check(Status="Rejection recommended")
        self.assertIn("Rejection recommended needs Evidence", output)
        code, output = self.check(Status="Rejection recommended", Evidence="I could not reproduce it.")
        self.assertIn("Rejection recommended needs Evidence", output)
        code, output = self.check(Status="Rejection recommended", Evidence="`src/api.py:1` returns before the change.")
        self.assertEqual(code, 0, output)

    def test_only_the_owner_rejects_a_blocking_finding(self) -> None:
        code, output = self.check(Status="Rejected", Evidence="`tests/security/test_api.py::test_refused`")
        self.assertIn("only the owner rejects", output)
        code, output = self.check(Status="Rejected", Evidence="`tests/security/test_api.py::test_refused`", **{"Owner decision": "None."})
        self.assertIn("only the owner rejects", output)
        code, output = self.check(Status="Rejected", Evidence="`src/api.py:1` refuses it.", **{"Owner decision": "Rejected by Joe, 2026-12-13"})
        self.assertEqual(code, 0, output)
        code, output = self.check(Status="Rejected", Evidence="`src/api.py:1` refuses it.", Severity="Minor", Impact="Low")
        self.assertEqual(code, 0, output)

    def test_fixed_needs_the_passing_commit(self) -> None:
        code, output = self.check(Status="Fixed")
        self.assertIn("Fixed needs Passes on", output)
        code, output = self.check(Status="Fixed", **{"Passes on": "N/A"})
        self.assertIn("Fixed needs Passes on", output)
        code, output = self.check(Status="Fixed", **{"Passes on": "9b03e11"})
        self.assertEqual(code, 0, output)

    def test_paths_outside_the_project_and_line_zero_fail(self) -> None:
        code, output = self.check(**{"Place": "`/etc/passwd:1`"})
        self.assertIn("Place file /etc/passwd is not a file in the project", output)
        code, output = self.check(**{"Place": "`src/api.py:0`"})
        self.assertIn("a line of 1 or more", output)
        code, output = self.check(**{"Proof test": "`../outside.py::test_x`"})
        self.assertIn("is not a file in the project", output)

    def test_unchanged_template_placeholder_fails(self) -> None:
        code, output = self.check(**{"Proof test": "`[tests/security/api_test.php::test_update_by_other_user]`", "Place": "`[src/api.php:42]`"})
        self.assertIn("S1: no Proof test", output)
        self.assertIn("S1: no Place", output)

    def test_duplicate_ids_fail(self) -> None:
        self.check()
        path = self.project / "security-findings.md"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("## Ideas not proved", text[text.index("## S1"):text.index("## Ideas")] + "## Ideas not proved"), encoding="utf-8")
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(path), "--root", str(self.project)], capture_output=True, text=True, check=False)
        self.assertIn("S1: the ID is used more than one time", result.stdout)

    def test_status_key_and_levels(self) -> None:
        code, output = self.check(Status="Done", Key="src/api.py close_task", Severity="Huge", Impact="Bad")
        for text in ("Status must be one of", "Key must have 3 parts", "Severity must be one of", "Impact must be one of"):
            self.assertIn(text, output)

    def test_template_has_each_field(self) -> None:
        text = TEMPLATE.read_text(encoding="utf-8")
        for name in GOOD:
            self.assertIn(f"**{name}:**", text, name)

    def test_unreadable_file_is_exit_2(self) -> None:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.project / "none.md")], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
