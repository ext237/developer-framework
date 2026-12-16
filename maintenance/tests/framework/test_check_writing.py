"""Tests for the writing checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the asd-ste100 writing checker still finds each problem correctly.
The checker is framework/skills/asd-ste100/scripts/check_writing.py. Projects run the checker on their Markdown documents.
The developer-framework repository also runs the checker on its own Markdown documents.

How to run this test file:
    Run this test file when its script or this test file changes, when the owner asks, and before a release.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_writing.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[3] / "framework" / "skills" / "asd-ste100" / "scripts" / "check_writing.py"

GOOD = "# Guide\n\nRun the check before each merge.\n"
LONG = ("# Guide\n\nRun the check on each file in the folder and then record the result "
        "in the log and then send the log to the owner for a review today.\n")
VAGUE = "# Guide\n\nYou may run the check.\n"
QUOTED = '# Guide\n\nDo not write "just" in an instruction.\n'


class CheckWritingTest(unittest.TestCase):
    """Each test writes one Markdown file and runs the checker on that Markdown file."""

    def setUp(self) -> None:
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)

    def tearDown(self) -> None:
        self.folder.cleanup()

    # Write one file, run the checker, and return the exit code and the output.
    def run_check(self, text: str, *options: str) -> tuple[int, str]:
        path = self.root / "doc.md"
        path.write_text(text, encoding="utf-8")
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), *options, str(path)],
                                capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_short_sentence_passes(self) -> None:
        code, output = self.run_check(GOOD)
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures; 0 warnings", output)

    def test_long_sentence_fails_in_controlled_profile(self) -> None:
        code, output = self.run_check(LONG)
        self.assertEqual(code, 1, output)
        self.assertIn("29 words (limit 25)", output)

    def test_long_sentence_is_a_warning_in_general_profile(self) -> None:
        code, output = self.run_check(LONG, "--profile", "general")
        self.assertEqual(code, 0, output)
        self.assertIn("WARN", output)

    def test_vague_word_is_reported(self) -> None:
        _, output = self.run_check(VAGUE)
        self.assertIn('vague word "may"', output)

    def test_quoted_example_is_not_reported(self) -> None:
        code, output = self.run_check(QUOTED)
        self.assertEqual(code, 0, output)
        self.assertNotIn("vague word", output)

    def test_no_files_is_exit_2(self) -> None:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.root / "missing")],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
