"""Tests for the missing-tool summary of the repository checks.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

The script is maintenance/scripts/run_checks.py. This test file checks that the final summary finds each missing tool.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/repo/test_run_checks.py
    Run all the repo tests:  python3 -B -m unittest discover -s maintenance/tests/repo
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "run_checks.py"
SPEC = importlib.util.spec_from_file_location("run_checks", SCRIPT)
RUN_CHECKS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RUN_CHECKS)


class MissingToolsTest(unittest.TestCase):
    """Each test gives check output to the summary function."""

    def test_test_failure_format(self) -> None:
        output = "AssertionError: MISSING DEPENDENCY: php. The test did not run."
        self.assertEqual(RUN_CHECKS.missing_in_output(output), {"php"})

    def test_needed_by_format(self) -> None:
        output = "  MISSING DEPENDENCY gitleaks (needed by: Secret scan (Gitleaks)): brew install gitleaks"
        self.assertEqual(RUN_CHECKS.missing_in_output(output), {"gitleaks"})

    def test_package_name_with_a_scope(self) -> None:
        output = "  MISSING DEPENDENCY @axe-core/playwright (needed by: Test tests/wcag/contrast.js): npm install"
        self.assertEqual(RUN_CHECKS.missing_in_output(output), {"@axe-core/playwright"})

    def test_sentence_after_the_marker_is_not_a_tool(self) -> None:
        output = "MISSING DEPENDENCY: a check did not run because a tool is missing."
        self.assertEqual(RUN_CHECKS.missing_in_output(output), set())


if __name__ == "__main__":
    unittest.main()
