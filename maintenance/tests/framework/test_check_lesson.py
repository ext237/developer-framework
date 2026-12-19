"""Tests for the lesson checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the lesson checker finds an incomplete lesson and each type of project detail.
The checker is framework/skills/team-workflow/scripts/check_lesson.py. Projects run the checker before an agent sends a lesson.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_lesson.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[3] / "framework" / "skills" / "team-workflow" / "scripts" / "check_lesson.py"
FRAMEWORK = "https://github.com/ext237/developer-framework"

GOOD = """# Lesson: Build / Ignored rule / framework/skills/php/references/security.md / Input

## What occurred

A query got a limit value with no range check. The php skill loaded, because the session read its security reference. The agent did not obey the input rule.

## Occurrences

- 2026-12-01: an export limit.
- 2026-12-09: a page size.

## Framework version

c385478

## Patch

```diff
--- a/framework/skills/php/references/security.md
+++ b/framework/skills/php/references/security.md
@@ -3,1 +3,1 @@
-3. Validate input.
+3. Validate each number from a request against its range, before the first use.
```

## Reason

The old rule did not say "range", so the agent checked only the type.

## Evaluation case

Request: add a page size parameter to a list. Expected result: the code rejects a value above the maximum.
"""


class CheckLessonTests(unittest.TestCase):
    # Make a small project with a setup record, a skill with a source address, and a Git remote.
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.project = Path(self.temp.name)
        (self.project / ".agents" / "skills" / "team-workflow").mkdir(parents=True)
        (self.project / ".agents" / "skills" / "team-workflow" / "SKILL.md").write_text(
            f'---\nname: team-workflow\nmetadata:\n  source: "{FRAMEWORK}"\n---\n', encoding="utf-8")
        (self.project / ".agents" / "setup.json").write_text(
            json.dumps({"answers": {"project_code": "ACME", "project_name": "Harbor Portal"}}), encoding="utf-8")
        (self.project / "src").mkdir()
        (self.project / "src" / "export.php").write_text("<?php\n", encoding="utf-8")
        subprocess.run(["git", "init", "-q"], cwd=self.project, check=True)
        subprocess.run(["git", "remote", "add", "origin", "git@github.com:acme-co/harbor-site.git"], cwd=self.project, check=True)

    def tearDown(self) -> None:
        self.temp.cleanup()

    # Write the lesson text, run the checker, and return the exit code and the output.
    def run_check(self, text: str) -> tuple[int, str]:
        lesson = self.project / ".agents" / "lessons-outbox" / "ACME-L001.md"
        lesson.parent.mkdir(parents=True, exist_ok=True)
        lesson.write_text(text, encoding="utf-8")
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(lesson), "--project", str(self.project)],
                                capture_output=True, text=True, check=False)
        return result.returncode, result.stdout

    def test_good_lesson_passes(self) -> None:
        code, output = self.run_check(GOOD)
        self.assertEqual(code, 0, output)

    def test_framework_address_is_allowed(self) -> None:
        code, output = self.run_check(GOOD.replace("c385478", f"c385478, from {FRAMEWORK}"))
        self.assertEqual(code, 0, output)

    def test_missing_field_fails(self) -> None:
        code, output = self.run_check(GOOD.replace("## Reason", "## Notes"))
        self.assertEqual(code, 1)
        self.assertIn("Reason: the field is missing", output)

    def test_placeholder_field_fails(self) -> None:
        code, output = self.run_check(GOOD.replace(
            'The old rule did not say "range", so the agent checked only the type.',
            "[Why the patch prevents the problem.]"))
        self.assertEqual(code, 1)
        self.assertIn("Reason: the field is missing", output)

    def test_old_size_field_is_allowed(self) -> None:
        code, output = self.run_check(GOOD.replace("## Reason", "## Size\n\nSame.\n\n## Reason"))
        self.assertEqual(code, 0, output)

    def test_pending_or_empty_patch_fails(self) -> None:
        before, _, rest = GOOD.partition("## Patch\n\n")
        _, _, after = rest.partition("## Reason")
        for patch in ("Pending.", "```diff\n```"):
            with self.subTest(patch=patch):
                code, output = self.run_check(before + "## Patch\n\n" + patch + "\n\n## Reason" + after)
                self.assertEqual(code, 1)
                self.assertIn("Patch: give a unified diff", output)

    def test_bad_key_fails(self) -> None:
        for title in ("Build / Ignored rule / php security", "Coding / Ignored rule / framework/x.md / A",
                      "Build / No change needed / framework/x.md / A", "Build / Ignored rule / .agents/skills/php/x.md / A"):
            with self.subTest(title=title):
                code, output = self.run_check(GOOD.replace(GOOD.splitlines()[0], f"# Lesson: {title}"))
                self.assertEqual(code, 1)
                self.assertIn("title:", output)

    def test_project_patch_path_fails(self) -> None:
        code, output = self.run_check(GOOD.replace("a/framework/skills/php/references/security.md", "a/.agents/skills/php/references/security.md", 1))
        self.assertEqual(code, 1)
        self.assertIn("not a framework repository path", output)

    def test_project_details_fail(self) -> None:
        cases = {
            "project code": "The ACME export failed.",
            "project name": "The Harbor Portal export failed.",
            "repository": "See acme-co/harbor-site for the code.",
            "project path": "The fault was in src/export.php line 4.",
            "email": "Ask joe@example.com about it.",
            "web address": "It showed at https://harbor.example.com/export.",
            # Build the fake secret at run time, so that the secret scan does not find it in this file.
            "secret": "The test used token=" + "abc123" + "def456.",
        }
        for name, sentence in cases.items():
            with self.subTest(name=name):
                code, output = self.run_check(GOOD.replace("The agent did not obey the input rule.", sentence))
                self.assertEqual(code, 1, f"{name}: {output}")

    def test_private_terms_file(self) -> None:
        (self.project / ".agents" / "private-terms.txt").write_text("Bayside Dental\n", encoding="utf-8")
        code, output = self.run_check(GOOD.replace("an export limit", "the Bayside Dental export limit"))
        self.assertEqual(code, 1)
        self.assertIn("Bayside Dental", output)

    def test_unreadable_file(self) -> None:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.project / "none.md")],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
