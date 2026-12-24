"""Tests for the document check.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the document check runs the right checkers, selects the writing profile for each file,
keeps the links between documents checked, and gives the right exit code.
The script is framework/skills/docs-repository/scripts/check_docs.py. Projects run it on their documents.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_docs.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
SKILLS = ROOT / "framework" / "skills"
DOC_SKILLS = ("docs-repository", "docs-features", "docs-tasks", "asd-ste100")
GIT = ["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false",
       "-c", "core.hooksPath=/dev/null"]

# 29 words: more than the controlled limits, and less than the agent limit of 30.
LONG = ("Run the check on each file in the folder and then record the result in the log and then send "
        "the log to the owner for a review today.")
GOOD_TASK = re.search(r"~~~~markdown\n(.*?)\n~~~~", (SKILLS / "docs-tasks" / "references" / "example.md")
                      .read_text(encoding="utf-8"), re.S).group(1)
FID = "JAMES-004"
FOLDER = f"docs/milestones/milestone-1/{FID}-field-history"
SPEC = f"""# {FID}-FEATURE: Field history

**Status:** Draft

**{FID}-R01** When a user changes an audited field of a task, the system must save the field key.

**{FID}-R02** The system must not save a history row when the new value is the same as the old value.
"""
MAP = f"""# {FID}-TASKS: Field history

**Status:** Approved
**Approved by:** Owner, 2026-12-03.

| Task | Title | Result | Covers | Depends on | Estimate | Tier | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {FID}-T02 | Record | 2 rows saved. | {FID}-R01, {FID}-R02 | None | 50 min | t2 | Ready |
"""


# A missing tool fails the test. The message names the tool and its install command, so that the owner can decide.
def require(test: unittest.TestCase, ready: object, tool: str, install: str) -> None:
    if not ready:
        test.fail(f"MISSING DEPENDENCY: {tool}. The test did not run. Ask the owner to approve the install: {install}")


class CheckDocsTest(unittest.TestCase):
    """Each test makes a project with the document skills installed, and runs the document check in it."""

    def setUp(self) -> None:
        self.project = Path(os.path.realpath(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, self.project, True)
        for name in DOC_SKILLS:
            shutil.copytree(SKILLS / name, self.project / ".agents" / "skills" / name,
                            ignore=shutil.ignore_patterns("__pycache__"))
        self.write("README.md", "# Demo\n\n## Overview\n\nThe demo project.\n")
        self.write("LICENSE", "MIT\n")

    def write(self, name: str, text: str) -> Path:
        path = self.project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    # Write a feature with a task map and one task file, and the source files that the task names.
    def feature(self, task: str = GOOD_TASK.replace(f"**Depends on:** {FID}-T01", "**Depends on:** None")) -> None:
        self.write(f"{FOLDER}/{FID}-FEATURE.md", SPEC)
        self.write(f"{FOLDER}/{FID}-QA.md", f"# {FID}-QA: Field history\n\n**{FID}-Q01** Saves rows.\n\n**{FID}-Q02** Saves no row.\n")
        self.write(f"{FOLDER}/{FID}-TASKS.md", MAP)
        self.write(f"{FOLDER}/tasks/{FID}-T02-record-task-changes.md", task)
        self.write("docs/README.md", f"# Documents\n\n| Feature | Status |\n| --- | --- |\n| [{FID}]({FOLDER}/{FID}-FEATURE.md) | Draft |\n")
        for path in ("app/Models/Task.php", "app/Services/TaskService.php",
                     "tests/Feature/Audit/FieldChangeRecorderTest.php", "tests/Feature/TaskUpdateTest.php",
                     "app/Http/Controllers/TaskController.php"):
            self.write(path, "<?php\n")

    def run_check(self, *args: str) -> tuple[int, str]:
        script = self.project / ".agents" / "skills" / "docs-repository" / "scripts" / "check_docs.py"
        result = subprocess.run([sys.executable, "-I", str(script), "--root", ".", *args], cwd=self.project,
                                capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def git(self, *args: str) -> None:
        subprocess.run([*GIT, *args], cwd=self.project, check=True, capture_output=True)

    def test_full_check_runs_each_checker_that_applies(self) -> None:
        self.feature()
        code, output = self.run_check()
        self.assertIn("DOCS CHECK (full check)", output)
        for name in ("Repository documents", "Feature documents", "Task files", "Writing (agent)", "Writing (controlled)"):
            self.assertIn(f": {name}", output)
        self.assertNotIn("Project spec", output)
        self.assertRegex(output, r"DOCS CHECK: \d+ checks; \d+ passed; \d+ failed; 0 not run\.")

    def test_failure_gives_exit_1_and_the_details(self) -> None:
        self.feature()
        self.write("docs/guide.md", f"# Guide\n\n{LONG}\n")
        code, output = self.run_check("docs/guide.md")
        self.assertEqual(code, 1, output)
        self.assertIn("FAIL: Writing (controlled)", output)
        self.assertIn("29 words (limit 25)", output)
        self.assertIn("1 failed", output)

    def test_task_file_uses_the_agent_profile(self) -> None:
        self.feature()
        task = GOOD_TASK.replace(f"**Depends on:** {FID}-T01", "**Depends on:** None").replace(
            "Saves each change to a task's fields in the task history.", LONG)
        path = self.write(f"{FOLDER}/tasks/{FID}-T02-record-task-changes.md", task)
        code, output = self.run_check(str(path.relative_to(self.project)))
        self.assertIn("PASS: Writing (agent)", output)
        self.assertNotIn("Writing (controlled)", output)
        self.write(f"{FOLDER}/{FID}-QA.md", f"# {FID}-QA: Field history\n\n{LONG}\n\n**{FID}-Q01** Saves rows.\n\n**{FID}-Q02** Saves no row.\n")
        code, output = self.run_check(f"{FOLDER}/{FID}-QA.md")
        self.assertIn("FAIL: Writing (controlled)", output)

    def test_hand_back_uses_the_agent_profile(self) -> None:
        self.write(".agents/runs/JAMES-004-T02/hand-back-developer.md", f"# Hand-back\n\n{LONG}\n")
        self.write(".agents/runs/JAMES-004-T02/findings.md", f"# Findings\n\n{LONG}\n")
        code, output = self.run_check(".agents/runs/JAMES-004-T02/hand-back-developer.md", ".agents/runs/JAMES-004-T02/findings.md")
        self.assertIn("PASS: Writing (agent)", output)
        self.assertIn("FAIL: Writing (controlled)", output)
        self.assertEqual(code, 1)

    def test_changed_task_file_still_checks_the_links_to_other_documents(self) -> None:
        self.feature()
        # The task covers R02. Remove R02 from the feature spec: only the feature spec changes on disk,
        # but the check of the task file finds the broken link.
        self.write(f"{FOLDER}/{FID}-FEATURE.md", SPEC.split(f"\n**{FID}-R02**")[0] + "\n")
        code, output = self.run_check(f"{FOLDER}/tasks/{FID}-T02-record-task-changes.md")
        self.assertEqual(code, 1, output)
        self.assertIn(f"covers {FID}-R02, which is not in the feature spec", output)
        self.assertIn("Feature documents", output)

    def test_file_outside_the_docs_runs_only_the_writing_check(self) -> None:
        self.feature()
        self.write("notes/plan.md", "# Plan\n\nRun the check before each merge.\n")
        code, output = self.run_check("notes/plan.md")
        self.assertEqual(code, 0, output)
        self.assertIn("DOCS CHECK: 1 checks; 1 passed; 0 failed; 0 not run.", output)

    def test_no_document_is_a_pass_with_a_note(self) -> None:
        self.write("app/main.py", "print(1)\n")
        code, output = self.run_check("app/main.py")
        self.assertEqual(code, 0, output)
        self.assertIn("No document checker applies", output)

    def test_generated_markdown_is_not_checked(self) -> None:
        # The built chat skills have one H1 title for each file of the skill. Neither check reads them.
        self.write("framework/chat-skills/brand-skill.md", f"# Brand\n\n{LONG}\n\n# File: one.md\n")
        self.write("dist/notes.md", f"# Notes\n\n{LONG}\n")
        code, output = self.run_check("framework/chat-skills/brand-skill.md", "dist/notes.md")
        self.assertEqual(code, 0, output)
        self.assertNotIn("Writing", output)
        code, output = self.run_check()
        self.assertNotIn("brand-skill.md", output)
        self.assertNotIn("dist/notes.md", output)

    def test_checker_that_is_not_installed_is_not_run(self) -> None:
        self.feature()
        shutil.rmtree(self.project / ".agents" / "skills" / "docs-tasks")
        code, output = self.run_check(f"{FOLDER}/{FID}-TASKS.md")
        self.assertIn("NOT RUN: Task files. the checker docs-tasks/scripts/check_tasks.py is not installed", output)
        self.assertIn("1 not run", output)
        self.assertNotIn("PASS: Task files", output)

    def test_repository_document_change_runs_the_repository_checker(self) -> None:
        (self.project / "LICENSE").unlink()
        code, output = self.run_check("README.md")
        self.assertEqual(code, 1, output)
        self.assertIn("FAIL: Repository documents", output)
        self.assertIn("LICENSE: required document is missing", output)

    def test_staged_files_run_the_cross_document_checks(self) -> None:
        require(self, shutil.which("git"), "git", "brew install git")
        self.feature()
        self.git("init", "-q", "-b", "main")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "Base")
        self.write("app/new.py", "print(1)\n")
        self.git("add", "app/new.py")
        code, output = self.run_check("--staged")
        self.assertIn("DOCS CHECK (1 changed files)", output)
        self.assertIn(": Repository documents", output)
        self.assertIn(": Task files", output)
        self.assertIn(": Feature documents", output)
        self.assertNotIn("Writing", output)

    def test_files_and_a_git_option_are_refused(self) -> None:
        code, output = self.run_check("--changed", "README.md")
        self.assertEqual(code, 2, output)

    def test_individual_checkers_still_run_on_their_own(self) -> None:
        self.feature()
        skills = self.project / ".agents" / "skills"
        for script, args in (("docs-tasks/scripts/check_tasks.py", ["docs", "--root", "."]),
                             ("docs-features/scripts/check_feature_docs.py", ["docs"]),
                             ("asd-ste100/scripts/check_writing.py", ["--profile", "agent", "README.md"]),
                             ("docs-repository/scripts/check_repo_docs.py", ["."])):
            result = subprocess.run([sys.executable, "-I", str(skills / script), *args], cwd=self.project,
                                    capture_output=True, text=True, check=False)
            self.assertIn(result.returncode, (0, 1), script + result.stderr)


class HookTest(unittest.TestCase):
    """The stop hook and the pre-commit hook use the document check."""

    def test_stop_hook_runs_the_document_check(self) -> None:
        checks = json.loads((ROOT / "framework" / "hooks" / "checks.json").read_text(encoding="utf-8"))["checks"]
        documents = [check for check in checks if check["name"] == "Documents"]
        self.assertEqual(len(documents), 1)
        self.assertIn(".agents/skills/docs-repository/scripts/check_docs.py", documents[0]["command"])
        self.assertIn("{files}", documents[0]["command"])
        for check in checks:
            self.assertFalse(any(part.endswith(("check_tasks.py", "check_feature_docs.py", "check_project_spec.py"))
                                 for part in check["command"]), check["name"])

    def test_pre_commit_template_runs_the_document_check(self) -> None:
        text = (SKILLS / "docs-repository" / "assets" / "pre-commit-template.sh").read_text(encoding="utf-8")
        self.assertIn('CHECKER=".agents/skills/docs-repository/scripts/check_docs.py"', text)


if __name__ == "__main__":
    unittest.main()
