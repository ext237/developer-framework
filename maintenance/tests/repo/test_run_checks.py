"""Tests for the missing-tool summary and the framework test selection of the repository checks.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

The script is maintenance/scripts/run_checks.py. This test file checks that the final summary finds each missing tool,
that --fast and --browser split the framework tests, and that the parallel run combines the results.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/repo/test_run_checks.py
    Run all the repo tests:  python3 -B -m unittest discover -s maintenance/tests/repo
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
import shutil
import tempfile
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


class FrameworkTestSelectionTest(unittest.TestCase):
    """--fast leaves out the browser tests, and --browser runs only those."""

    def test_each_browser_test_file_exists(self) -> None:
        # A renamed file would make --fast run the browser tests again, and --browser run nothing.
        names = set(RUN_CHECKS.framework_files("all"))
        self.assertEqual(set(RUN_CHECKS.BROWSER_TESTS) - names, set())

    def test_fast_and_browser_split_the_framework_tests(self) -> None:
        everything = RUN_CHECKS.framework_files("all")
        fast, browser = RUN_CHECKS.framework_files("fast"), RUN_CHECKS.framework_files("browser")
        self.assertEqual(set(fast) & set(RUN_CHECKS.BROWSER_TESTS), set())
        self.assertEqual(set(browser), set(RUN_CHECKS.BROWSER_TESTS))
        self.assertEqual(sorted(fast + browser), everything)

    def test_a_skipped_test_file_gives_no_missing_tool(self) -> None:
        self.assertEqual(RUN_CHECKS.missing_tools(["framework"], []), {})

    def test_serial_run_for_the_times_uses_individual_files(self) -> None:
        name, command = RUN_CHECKS.framework_checks("all", serial=True)[0]
        self.assertEqual(name, "Framework tests")
        self.assertEqual(command[0], "python-files")
        self.assertEqual(command[2], "framework")


class RunParallelTest(unittest.TestCase):
    """Each test file runs in its own process, and one result covers all of them."""

    def setUp(self) -> None:
        self.folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.folder)

    # Write a test file with one test that passes or fails.
    def add_test(self, name: str, passes: bool) -> None:
        body = "self.assertTrue(True)" if passes else 'self.fail("the reason of this failure")'
        (self.folder / name).write_text(
            f"import unittest\n\nclass T(unittest.TestCase):\n    def test_one(self):\n        {body}\n", encoding="utf-8")

    def test_all_files_pass(self) -> None:
        self.add_test("test_a.py", True)
        self.add_test("test_b.py", True)
        result = RUN_CHECKS.run_parallel(["test_a.py", "test_b.py"], self.folder)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("ok   test_a.py", result.stdout)
        self.assertIn("ok   test_b.py", result.stdout)

    def test_one_failed_file_fails_the_result_and_shows_its_output(self) -> None:
        self.add_test("test_a.py", True)
        self.add_test("test_b.py", False)
        result = RUN_CHECKS.run_parallel(["test_a.py", "test_b.py"], self.folder)
        self.assertEqual(result.returncode, 1)
        self.assertIn("ok   test_a.py", result.stdout)
        self.assertIn("FAIL test_b.py", result.stdout)
        self.assertIn("the reason of this failure", result.stdout)

    def test_a_file_that_runs_no_test_fails(self) -> None:
        # unittest exits with 5 when discovery finds no test. A name with a typo must not pass.
        self.add_test("test_a.py", True)
        result = RUN_CHECKS.run_parallel(["test_missing.py"], self.folder)
        self.assertEqual(result.returncode, 1)

    def test_an_empty_list_fails(self) -> None:
        self.assertEqual(RUN_CHECKS.run_parallel([], self.folder).returncode, 1)


if __name__ == "__main__":
    unittest.main()
