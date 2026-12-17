"""Tests for the repository documents checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the docs-repository checker still finds each problem correctly.
The checker is framework/skills/docs-repository/scripts/check_repo_docs.py. Projects run the checker on their own documents.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_repo_docs.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CHECKER = Path(__file__).resolve().parents[3] / "framework" / "skills" / "docs-repository" / "scripts" / "check_repo_docs.py"

# A README with each usual heading and text in each section. The checker reports no problem for this README.
README = """# Demo

## Overview

A demo tool.

## Requirements

Python 3.10.

## Getting started

Run `demo`.

## Documentation

See [the guide](docs/guide.md).

## License

MIT. See [LICENSE](LICENSE).
"""


class RepoDocsTest(unittest.TestCase):
    """Each test starts from a complete temporary repository, changes one fact, and runs the checker."""

    # Make the complete temporary repository: the README, a LICENSE, and the guide that the README links to.
    def setUp(self) -> None:
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)
        self.write("README.md", README)
        self.write("LICENSE", "MIT License\n")
        self.write("docs/guide.md", "# Guide\n\nRun the tool.\n")

    def tearDown(self) -> None:
        self.folder.cleanup()

    def write(self, name: str, text: str) -> None:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    # Run the checker on the temporary repository. Return the exit code and the checker's output.
    def run_check(self, *options: str) -> tuple[int, str]:
        result = subprocess.run([sys.executable, "-I", str(CHECKER), str(self.root), *options],
                                capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_complete_repository_passes(self) -> None:
        code, output = self.run_check("--strict")
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures; 0 warnings", output)

    def test_missing_license_fails(self) -> None:
        (self.root / "LICENSE").unlink()
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("LICENSE: required document is missing", output)

    def test_broken_link_fails(self) -> None:
        (self.root / "docs" / "guide.md").unlink()
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("broken link: docs/guide.md", output)

    def test_tbd_section_fails(self) -> None:
        self.write("README.md", README.replace("Python 3.10.", "TBD"))
        code, output = self.run_check()
        self.assertEqual(code, 1, output)

    def test_missing_heading_is_a_warning(self) -> None:
        self.write("README.md", README.replace("## Requirements", "## Needs"))
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("no 'Requirements' heading", output)

    def test_strict_mode_fails_on_a_warning(self) -> None:
        self.write("README.md", README.replace("## Requirements", "## Needs"))
        code, output = self.run_check("--strict")
        self.assertEqual(code, 1, output)


if __name__ == "__main__":
    unittest.main()
