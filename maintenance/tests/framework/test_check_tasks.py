"""Tests for the task checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the docs-tasks checker still finds each problem correctly.
The checker is framework/skills/docs-tasks/scripts/check_tasks.py. Projects run the checker on their task files.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_tasks.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[3] / "framework" / "skills" / "docs-tasks"
SCRIPT = SKILL / "scripts" / "check_tasks.py"
FID = "JAMES-004"
FOLDER = f"{FID}-field-history"

# The rewritten task is the ~~~~ block in references/example.md.
GOOD_TASK = re.search(r"~~~~markdown\n(.*?)\n~~~~", (SKILL / "references" / "example.md").read_text(encoding="utf-8"), re.S).group(1)

SPEC = f"""# {FID}-FEATURE: Field history

**Status:** Approved

**{FID}-R01** When a user changes an audited field of a task, the system must save the field key.

**{FID}-R02** The system must not save a history row when the new value is the same as the old value.

**{FID}-R03** [security] Only users with `tasks.history.view` can read the history.
"""

QA = f"# {FID}-QA: Field history\n\n**{FID}-Q01** Saves rows.\n\n**{FID}-Q02** Saves no row.\n"

MAP = f"""# {FID}-TASKS: Field history

**Status:** Approved
**Approved by:** Owner, 2026-12-03.

| Task | Title | Result | Covers | Depends on | Estimate | Status |
| --- | --- | --- | --- | --- | --- | --- |
| {FID}-T01 | Table | Table exists. | {FID}-R01, {FID}-R03 | None | 30 min | Done |
| {FID}-T02 | Record | 2 rows saved. | {FID}-R01, {FID}-R02 | {FID}-T01 | 50 min | Ready |
| {FID}-T03 | Archive | Archive row. | {FID}-R01 | {FID}-T02 | 30 min | Draft |
| {FID}-T04 | Screen | History shows. | {FID}-R01 | {FID}-T02 | 60 min | Draft |
| {FID}-T05 | Projects | Project rows. | {FID}-R01 | {FID}-T02 | 45 min | Draft |
"""


# Build a repository with one feature, its map, and the given task files.
def make_repo(root: Path, tasks: dict[str, str]) -> None:
    """Write the docs and the source files that the good task names."""
    feature = root / "docs" / "features" / FOLDER
    (feature / "tasks").mkdir(parents=True)
    (feature / f"{FID}-FEATURE.md").write_text(SPEC, encoding="utf-8")
    (feature / f"{FID}-QA.md").write_text(QA, encoding="utf-8")
    (feature / f"{FID}-TASKS.md").write_text(MAP, encoding="utf-8")
    for name, text in tasks.items():
        (feature / "tasks" / name).write_text(text, encoding="utf-8")
    for path in ("app/Models/Task.php", "app/Services/TaskService.php"):
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text("<?php\n", encoding="utf-8")


# Run the checker and return the exit code and all output.
def run(root: Path) -> tuple[int, str]:
    """Run check_tasks.py on the temporary repository."""
    result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(root / "docs"), "--root", str(root)],
                            capture_output=True, text=True, check=False)
    return result.returncode, result.stdout + result.stderr


# Each test gets its own temporary repository.
class CheckTasksTests(unittest.TestCase):
    """Check that the rewritten example passes, and that each gap is found."""

    def check(self, tasks: dict[str, str]) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as folder:
            make_repo(Path(folder), tasks)
            return run(Path(folder))

    def test_rewritten_example_passes(self) -> None:
        code, output = self.check({f"{FID}-T02-record-task-changes.md": GOOD_TASK})
        self.assertEqual(code, 0, output)

    def test_missing_purpose_line_is_a_warning(self) -> None:
        self.assertNotIn("no purpose line", self.check({f"{FID}-T02-record-task-changes.md": GOOD_TASK})[1])
        task = GOOD_TASK.replace("Saves each change to a task's fields in the task history.\n\n", "")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 0, output)
        self.assertIn("no purpose line", output)
        self.assertNotIn("status must be", output)

    def test_then_without_value_fails(self) -> None:
        task = GOOD_TASK.replace("Then: `field_changes` has 0 rows for task 7.", "Then: no history is recorded.")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("no exact value", output)

    def test_vague_word_fails(self) -> None:
        task = GOOD_TASK.replace("for the columns in", "for the applicable columns in")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("applicable", output)

    def test_missing_path_fails(self) -> None:
        task = GOOD_TASK.replace("`app/Models/Task.php`", "`app/Models/Job.php`")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("app/Models/Job.php", output)

    def test_draft_task_problems_are_warnings(self) -> None:
        task = GOOD_TASK.replace("**Status:** Ready", "**Status:** Draft").replace("for the columns in", "for the relevant columns in")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 0, output)
        self.assertIn("WARN", output)

    def test_open_question_in_ready_task_fails(self) -> None:
        task = GOOD_TASK.replace("## Questions\n\nNone.", "## Questions\n\nWhich table stores the rows?")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("open question", output)

    def test_answered_questions_pass_up_to_the_cap(self) -> None:
        entry = '**Q{n}** (t0, 2026-12-15) Gap: "for the columns in" does not name the table.\nAnswer (coordinator): Use `field_changes`.\n\n'
        two = GOOD_TASK.replace("## Questions\n\nNone.", "## Questions\n\n" + entry.format(n=1) + entry.format(n=2))
        code, output = self.check({f"{FID}-T02-record-task-changes.md": two})
        self.assertEqual(code, 0, output)
        three = two.replace("## Questions\n\n", "## Questions\n\n" + entry.format(n=3))
        code, output = self.check({f"{FID}-T02-record-task-changes.md": three})
        self.assertEqual(code, 1)
        self.assertIn("The maximum is 2", output)

    def test_question_without_answer_fails(self) -> None:
        task = GOOD_TASK.replace("## Questions\n\nNone.", '## Questions\n\n**Q1** (t0, 2026-12-15) Gap: "for the columns in" does not name the table.')
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("has no Answer line", output)

    def test_missing_source_tag_is_a_warning(self) -> None:
        task = GOOD_TASK.replace(" [src: new]\n", "\n")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 0, output)
        self.assertIn("design choice without a source tag", output)
        self.assertNotIn("without a source tag", self.check({f"{FID}-T02-record-task-changes.md": GOOD_TASK})[1])
        with tempfile.TemporaryDirectory() as folder:
            make_repo(Path(folder), {f"{FID}-T02-record-task-changes.md": task})
            result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(Path(folder) / "docs"), "--root", folder, "--new-choices"],
                                    capture_output=True, text=True, check=False)
        self.assertIn("(no tag)", result.stdout)

    def test_source_that_does_not_exist_fails(self) -> None:
        for source, message in (("app/Missing.php", "does not exist"), (f"{FID}-R09", "does not exist"),
                                ("../outside.php", "a path in the repository"), ("/etc/hosts", "a path in the repository"),
                                ("JAMES-ADR-004", "no decision record")):
            task = GOOD_TASK.replace("[src: new]", f"[src: {source}]")
            code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
            self.assertEqual(code, 1, source)
            self.assertIn(message, output)

    def test_decision_record_is_a_source(self) -> None:
        task = GOOD_TASK.replace("[src: new]", "[src: JAMES-ADR-004]")
        with tempfile.TemporaryDirectory() as folder:
            make_repo(Path(folder), {f"{FID}-T02-record-task-changes.md": task})
            decisions = Path(folder) / "docs" / "project" / "decisions"
            decisions.mkdir(parents=True)
            (decisions / "JAMES-ADR-004-use-transactions.md").write_text("# JAMES-ADR-004\n", encoding="utf-8")
            code, output = run(Path(folder))
        self.assertEqual(code, 0, output)

    def test_new_choices_lists_only_new_sources(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            make_repo(Path(folder), {f"{FID}-T02-record-task-changes.md": GOOD_TASK})
            result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(Path(folder) / "docs"), "--root", folder, "--new-choices"],
                                    capture_output=True, text=True, check=False)
        self.assertIn("NEW CHOICES: 2.", result.stdout)
        self.assertIn("FieldChangeRecorder.php", result.stdout)
        self.assertNotIn("in `update()`", result.stdout)
        task = GOOD_TASK.replace(", new]", "]").replace("[src: new]", f"[src: {FID}-R01]")
        with tempfile.TemporaryDirectory() as folder:
            make_repo(Path(folder), {f"{FID}-T02-record-task-changes.md": task})
            result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(Path(folder) / "docs"), "--root", folder, "--new-choices"],
                                    capture_output=True, text=True, check=False)
        self.assertIn("NEW CHOICES: 0. The design check needs no model call.", result.stdout)

    def test_task_not_in_map_fails(self) -> None:
        task = GOOD_TASK.replace(f"# {FID}-T02:", f"# {FID}-T09:")
        code, output = self.check({f"{FID}-T09-extra.md": task})
        self.assertEqual(code, 1)
        self.assertIn("not in", output)

    def test_missing_tier_is_a_warning(self) -> None:
        self.assertNotIn("**Tier:**", self.check({f"{FID}-T02-record-task-changes.md": GOOD_TASK})[1])
        task = GOOD_TASK.replace("**Tier:** t2. The task changes a service that other features call.\n", "")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 0, output)
        self.assertIn("no **Tier:**", output)

    def test_wrong_tier_fails(self) -> None:
        task = GOOD_TASK.replace("**Tier:** t2.", "**Tier:** strong.")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("must start with t0", output)

    def test_security_task_below_t3_fails(self) -> None:
        task = GOOD_TASK.replace(f"**Covers:** {FID}-R01, {FID}-R02", f"**Covers:** {FID}-R01, {FID}-R02, {FID}-R03")
        task = task.replace("## Requirements\n", f"## Requirements\n\n**{FID}-R03** [security] Only users can read.\n")
        self.assertIn(f"{FID}-R03", task)
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("[security] requirement", output)
        for tier in ("t3", "t4"):
            code, output = self.check({f"{FID}-T02-record-task-changes.md": task.replace("**Tier:** t2.", f"**Tier:** {tier}.")})
            self.assertEqual(code, 0, output)

    def test_text_in_three_tasks_warns(self) -> None:
        line = "\nUse only disposable synthetic fixtures and approved local runners in each test.\n"
        tasks = {}
        for number in ("03", "04", "05"):
            text = GOOD_TASK.replace("**Status:** Ready", "**Status:** Draft").replace(f"{FID}-T02:", f"{FID}-T{number}:")
            tasks[f"{FID}-T{number}-part.md"] = text.replace("## Goal\n", "## Goal\n" + line)
        code, output = self.check(tasks)
        self.assertIn("move it to AGENTS.md", output)


if __name__ == "__main__":
    unittest.main()
