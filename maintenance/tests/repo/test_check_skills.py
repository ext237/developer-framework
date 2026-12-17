"""Tests for the skill format checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the skill format checker still finds each format error correctly.
The skill format checker is maintenance/scripts/check_skills.py. Only the developer-framework repository
runs the skill format checker, on the skills in framework/skills/.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/repo/test_check_skills.py
    Run all the repo tests:  python3 -B -m unittest discover -s maintenance/tests/repo
"""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "check_skills.py"


# Write one skill folder with the given SKILL.md text and tools.
def make_skill(root: Path, folder: str, skill_md: str, tools: list | None = None) -> None:
    """Create a temporary skill."""
    path = root / folder
    (path / "references").mkdir(parents=True)
    (path / "references" / "a.md").write_text("# A\n", encoding="utf-8")
    (path / "SKILL.md").write_text(skill_md, encoding="utf-8")
    if tools is not None:
        (path / "tools.json").write_text(json.dumps({"tools": tools}), encoding="utf-8")


# Run the checker on a temporary skills folder and return the exit code and the output.
# The tests folder is a separate temporary folder, so the real maintenance tests are not read.
def run(root: Path, tests: Path | None = None) -> tuple[int, str]:
    """Run check_skills.py on a folder."""
    tests = tests or root.parent / "no-tests"
    command = [sys.executable, "-I", str(SCRIPT), str(root), "--tests", str(tests)]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    return result.returncode, result.stdout


META = ('license: MIT\nmetadata:\n  author: "A"\n  copyright: "Copyright (c) 2026 A"\n'
        '  source: "https://example.com/repo"\n  notice: "Keep this notice."\n')
GOOD = "---\nname: demo\ndescription: A demo skill.\n" + META + "---\n\n# Demo\n\nRead [a](references/a.md).\n"
TOOL = {"name": "Git", "purpose": "Shows changes.", "level": "required", "check": "git --version", "docs": "https://git-scm.com/"}


# Each test gets its own temporary skills folder.
class CheckSkillsTests(unittest.TestCase):
    """Check that each kind of format problem is found."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "skills"
        self.root.mkdir()

    def test_good_skill_passes(self) -> None:
        make_skill(self.root, "demo", GOOD, [TOOL])
        self.assertEqual(run(self.root)[0], 0)

    def test_missing_license_and_metadata_are_found(self) -> None:
        make_skill(self.root, "demo", GOOD.replace(META, ""))
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("license must be MIT", out)
        self.assertIn("metadata has no source", out)

    def test_name_must_match_folder(self) -> None:
        make_skill(self.root, "other", GOOD)
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("does not match the folder", out)

    def test_broken_link_is_found(self) -> None:
        make_skill(self.root, "demo", GOOD.replace("references/a.md", "references/missing.md"))
        self.assertIn("broken link references/missing.md", run(self.root)[1])

    def test_sentence_check_is_found(self) -> None:
        make_skill(self.root, "demo", GOOD, [dict(TOOL, check="Open the app and look.")])
        self.assertIn("looks like a sentence", run(self.root)[1])

    def test_manual_tool_with_check_is_found(self) -> None:
        make_skill(self.root, "demo", GOOD, [dict(TOOL, level="manual")])
        self.assertIn("a manual tool has check null", run(self.root)[1])

    def test_script_without_test_file_is_found(self) -> None:
        make_skill(self.root, "demo", GOOD)
        (self.root / "demo" / "scripts").mkdir()
        (self.root / "demo" / "scripts" / "check_demo.py").write_text("print('demo')\n", encoding="utf-8")
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("demo/scripts/check_demo.py: no test file", out)

    def test_script_with_test_file_passes(self) -> None:
        make_skill(self.root, "demo", GOOD + "\nRun `scripts/check_demo.py`.\n")
        (self.root / "demo" / "scripts").mkdir()
        (self.root / "demo" / "scripts" / "check_demo.py").write_text("print('demo')\n", encoding="utf-8")
        tests = self.root.parent / "tests"
        tests.mkdir()
        (tests / "test_check_demo.py").write_text('"""Tests for demo/scripts/check_demo.py."""\n', encoding="utf-8")
        self.assertEqual(run(self.root, tests)[0], 0)

    def test_script_that_nothing_names_is_found(self) -> None:
        make_skill(self.root, "demo", GOOD)
        (self.root / "demo" / "scripts").mkdir()
        (self.root / "demo" / "scripts" / "check_demo.py").write_text("print('demo')\n", encoding="utf-8")
        self.assertIn("demo/scripts/check_demo.py: no instruction, tools.json, or hook setting names this script", run(self.root)[1])

    def test_script_named_in_tools_json_passes_the_use_check(self) -> None:
        make_skill(self.root, "demo", GOOD, [dict(TOOL, check="python3 scripts/check_demo.py --version")])
        (self.root / "demo" / "scripts").mkdir()
        (self.root / "demo" / "scripts" / "check_demo.py").write_text("print('demo')\n", encoding="utf-8")
        self.assertNotIn("names this script", run(self.root)[1])

    def test_hook_script_needs_a_setting_that_names_it(self) -> None:
        make_skill(self.root, "demo", GOOD)
        hooks = self.root.parent / "hooks"
        hooks.mkdir()
        (hooks / "hooks.py").write_text("print('hook')\n", encoding="utf-8")
        self.assertIn("hooks/hooks.py: no instruction", run(self.root)[1])
        (hooks / "settings-template.json").write_text('{"command": "python3 hooks.py guard"}', encoding="utf-8")
        self.assertNotIn("names this script", run(self.root)[1])


if __name__ == "__main__":
    unittest.main()
