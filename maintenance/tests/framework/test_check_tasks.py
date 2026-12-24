"""Tests for the task checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the docs-tasks checker still finds each problem correctly.
The checker is framework/skills/docs-tasks/scripts/check_tasks.py. Projects run the checker on their task files.
It also tests framework/skills/docs-tasks/scripts/parallel_tasks.py, which lists the tasks that can run at the same time.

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
PARALLEL = SKILL / "scripts" / "parallel_tasks.py"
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
SEC = f"# {FID}-SEC: Field history\n\n**{FID}-S01** A viewer reads the history of a task in another company.\n"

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
    feature = root / "docs" / "milestones" / "milestone-1" / FOLDER
    (feature / "tasks").mkdir(parents=True)
    (feature / f"{FID}-FEATURE.md").write_text(SPEC, encoding="utf-8")
    (feature / f"{FID}-QA.md").write_text(QA, encoding="utf-8")
    (feature / f"{FID}-SEC.md").write_text(SEC, encoding="utf-8")
    (feature / f"{FID}-TASKS.md").write_text(MAP, encoding="utf-8")
    for name, text in tasks.items():
        (feature / "tasks" / name).write_text(text, encoding="utf-8")
    for path in ("app/Models/Task.php", "app/Services/TaskService.php",
                 "tests/Feature/Audit/FieldChangeRecorderTest.php", "tests/Feature/TaskUpdateTest.php"):
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text("<?php\n", encoding="utf-8")


# Run the checker and return the exit code and all output.
def run(root: Path, *args: str) -> tuple[int, str]:
    """Run check_tasks.py on the temporary repository."""
    result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(root / "docs"), "--root", str(root), *args],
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

    def test_a_local_choice_is_not_a_new_choice(self) -> None:
        task = GOOD_TASK.replace("returns status `500`. [src: new]", "returns status `500`. [src: local]")
        self.assertNotEqual(task, GOOD_TASK)
        with tempfile.TemporaryDirectory() as folder:
            make_repo(Path(folder), {f"{FID}-T02-record-task-changes.md": task})
            code, output = run(Path(folder), "--new-choices", "--task", f"{FID}-T02")
        self.assertEqual(code, 0, output)
        self.assertNotIn("status `500`", output)
        self.assertIn("`app/Audit/FieldChangeRecorder.php` (new)", output)

    def test_sync_map_copies_an_added_security_case_only_for_a_requirement_of_the_row(self) -> None:
        task = GOOD_TASK.replace(f"**Covers:** {FID}-R01, {FID}-R02", f"**Covers:** {FID}-R01, {FID}-R02, {FID}-S01")
        self.assertNotEqual(task, GOOD_TASK)
        for covered, copied in ((f"{FID}-R02", True), (f"{FID}-R03", False)):
            with tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                make_repo(root, {f"{FID}-T02-record-task-changes.md": task})
                feature = root / "docs" / "milestones" / "milestone-1" / FOLDER
                (feature / f"{FID}-SEC.md").write_text(SEC + f"\n**Covers:** {covered}\n", encoding="utf-8")
                _, output = run(root, "--sync-map")
                row = next(line for line in (feature / f"{FID}-TASKS.md").read_text(encoding="utf-8").splitlines()
                           if line.startswith(f"| {FID}-T02 "))

                # S01 tests R02, which the row covers: the map gets S01. S01 tests R03, which the row does not cover: a change of scope.
                self.assertEqual(f"{FID}-S01" in row, copied, output)
                self.assertEqual("change of scope" in output, not copied, output)

    def test_handoff_base_requires_the_protected_test_in_the_commit(self) -> None:
        task_id = f"{FID}-T02"
        test_path = "tests/Feature/Audit/FieldChangeRecorderTest.php"
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            make_repo(root, {f"{task_id}-record-task-changes.md": GOOD_TASK})
            git = ["git", "-c", "user.name=Test", "-c", "user.email=test@example.com",
                   "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null"]
            subprocess.run([*git, "init", "-q"], cwd=root, check=True, capture_output=True)
            subprocess.run([*git, "add", "--", "docs"], cwd=root, check=True, capture_output=True)
            subprocess.run([*git, "commit", "-qm", "Add task"], cwd=root, check=True, capture_output=True)
            subprocess.run([*git, "add", "-f", "--", test_path], cwd=root, check=True, capture_output=True)
            subprocess.run([*git, "commit", "-qm", "Add protected test"], cwd=root, check=True, capture_output=True)
            code, output = run(root, "--handoff-base", "HEAD~1", "--task", task_id)
            self.assertEqual(code, 1, output)
            self.assertIn(f"protected test file {test_path} is missing from handoff base", output)
            unrelated = root / "docs" / "milestones" / "milestone-1" / FOLDER / "tasks" / f"{FID}-T03-archive.md"
            unrelated.write_text("# Incomplete task\n", encoding="utf-8")
            code, output = run(root, "--handoff-base", "HEAD", "--task", task_id)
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
        self.assertIn("lists no S ID", output)
        task = task.replace(f"{FID}-R02, {FID}-R03", f"{FID}-R02, {FID}-R03, {FID}-S01")
        for tier in ("t3", "t4"):
            raised = task.replace("**Tier:** t2.", f"**Tier:** {tier}.").replace(
                "**Patterns:** None.", "**Patterns:** None.\n**Invariants:** The row count equals the changed audited fields.")
            code, output = self.check({f"{FID}-T02-record-task-changes.md": raised})
            self.assertEqual(code, 0, output)

    def test_missing_or_unknown_type_fails(self) -> None:
        for task in (GOOD_TASK.replace("**Type:** feature\n", ""), GOOD_TASK.replace("**Type:** feature", "**Type:** chore")):
            code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
            self.assertEqual(code, 1)
            self.assertIn("**Type:** must be one of", output)

    def test_type_needs_its_lines(self) -> None:
        task = GOOD_TASK.replace("**Type:** feature", "**Type:** bugfix")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("needs a **Defect:** line", output)
        task = task.replace("**Type:** bugfix", f"**Type:** bugfix\n**Defect:** {FID}-D03")
        self.assertEqual(self.check({f"{FID}-T02-record-task-changes.md": task})[0], 0)

    def test_general_security_phrase_fails(self) -> None:
        task = GOOD_TASK.replace("**Output:** None. This task shows no value.", "**Output:** Follow security best practices.")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("general reminder", output)

    def test_none_control_needs_a_reason_when_changes_has_a_trigger(self) -> None:
        task = GOOD_TASK.replace("Use one database transaction", "Add the route `PATCH /tasks/{id}`. Use one database transaction")
        task = task.replace("**Input:** None. The values come from", "**Input:** None.\n**Note:** The values come from")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("**Input:** None. needs a reason", output)

    def test_controls_fact_alone_does_not_need_a_property_test(self) -> None:
        task = GOOD_TASK.replace("    - Kind: property\n", "    - Kind: example\n")
        self.assertIn("**Data:** Do not write", task)
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 0, output)
        self.assertNotIn("property test", output)

    def test_security_task_needs_a_property_test_on_each_tier(self) -> None:
        examples = GOOD_TASK.replace("    - Kind: property\n", "    - Kind: example\n")
        secure = examples.replace(f"**Covers:** {FID}-R01, {FID}-R02", f"**Covers:** {FID}-R01, {FID}-R02, {FID}-S01")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": secure})
        self.assertEqual(code, 1, output)
        self.assertIn("S ID in **Covers**, so it needs a property test", output)
        tagged = examples.replace(f"**Covers:** {FID}-R01, {FID}-R02", f"**Covers:** {FID}-R01, {FID}-R02, {FID}-R03")
        tagged = tagged.replace("## Requirements\n", f"## Requirements\n\n**{FID}-R03** [security] Only users can read.\n")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": tagged})
        self.assertEqual(code, 1, output)
        self.assertIn("covers a [security] requirement, so it needs a property test", output)

    def test_high_tier_invariant_needs_a_property_test(self) -> None:
        examples = GOOD_TASK.replace("    - Kind: property\n", "    - Kind: example\n").replace("**Tier:** t2.", "**Tier:** t3.")
        line = "**Patterns:** None."
        missing = self.check({f"{FID}-T02-record-task-changes.md": examples})
        self.assertEqual(missing[0], 1, missing[1])
        self.assertIn("a t3 task needs an **Invariants:** line", missing[1])
        bare = self.check({f"{FID}-T02-record-task-changes.md": examples.replace(line, line + "\n**Invariants:** None.")})
        self.assertEqual(bare[0], 1, bare[1])
        self.assertIn("**Invariants:** None. needs a reason", bare[1])
        reason = examples.replace(line, line + "\n**Invariants:** None. The task renames a label only.")
        self.assertEqual(self.check({f"{FID}-T02-record-task-changes.md": reason})[0], 0)
        stated = examples.replace(line, line + "\n**Invariants:** The total of each invoice equals the sum of its lines.")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": stated})
        self.assertEqual(code, 1, output)
        self.assertIn("t3 and has an **Invariants:** line, so it needs a property test", output)
        self.assertEqual(self.check({f"{FID}-T02-record-task-changes.md": stated.replace(
            "4. `test_row_count_equals_changed_audited_fields`\n    - Kind: example",
            "4. `test_row_count_equals_changed_audited_fields`\n    - Kind: property")})[0], 0)

    def test_low_tier_invariant_can_use_example_tests(self) -> None:
        task = GOOD_TASK.replace("    - Kind: property\n", "    - Kind: example\n").replace(
            "**Patterns:** None.", "**Patterns:** None.\n**Invariants:** The row count equals the changed fields.")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 0, output)

    def test_run_line_must_name_the_task_tests(self) -> None:
        task = GOOD_TASK.replace("**Run:** `php artisan test --filter=FieldChangeRecorderTest`", "**Run:** `php artisan test`")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("**Run:** must name", output)

    def test_done_task_needs_a_done_record(self) -> None:
        task = GOOD_TASK.replace("**Status:** Ready", "**Status:** Done")
        code, output = self.check({f"{FID}-T02-record-task-changes.md": task})
        self.assertEqual(code, 1)
        self.assertIn("**Done record:**", output)
        task = task.replace("**Patterns:** None.", "**Patterns:** None.\n**Done record:** 2026-12-20, commit 3f9c2a1, 180 code lines, 95 test lines.")
        self.assertEqual(self.check({f"{FID}-T02-record-task-changes.md": task})[0], 0)

    def test_cross_feature_dependency_in_map_and_task(self) -> None:
        local_name = f"{FID}-T02-record-task-changes.md"
        task = GOOD_TASK.replace(f"**Depends on:** {FID}-T01", "**Depends on:** JAMES-005-T01")
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            make_repo(root, {local_name: task})
            features = root / "docs" / "milestones" / "milestone-1"
            local_map = features / FOLDER / f"{FID}-TASKS.md"
            local_map.write_text(MAP.replace(f"| {FID}-T01 | 50 min |", "| JAMES-005-T01 | 50 min |"),
                                 encoding="utf-8")
            missing, output = run(root)
            self.assertEqual(missing, 1, output)
            self.assertIn("JAMES-005-T01, which is not in any task map", output)
            other = features / "JAMES-005-engine"
            other.mkdir()
            other_map = other / "JAMES-005-TASKS.md"
            other_map.write_text(
                "| Task | Depends on |\n| --- | --- |\n| JAMES-005-T01 | None |\n",
                encoding="utf-8")
            code, output = run(root)
            self.assertEqual(code, 0, output)
            other_map.write_text(
                f"| Task | Depends on |\n| --- | --- |\n| JAMES-005-T01 | {FID}-T02 |\n",
                encoding="utf-8")
            code, output = run(root)
            self.assertEqual(code, 1, output)
            self.assertIn("task dependency cycle", output)

    def test_parallel_tasks_checks_across_features(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            features = Path(folder) / "docs" / "milestones" / "milestone-1"
            tasks = [
                ("JAMES-004", "JAMES-004-T01", "None", "Package.swift"),
                ("JAMES-005", "JAMES-005-T01", "None", "Package.swift"),
                ("JAMES-006", "JAMES-006-T01", "JAMES-004-T01", "Sources/Engine.swift"),
                ("JAMES-007", "JAMES-007-T01", "None", "Sources/Screen.swift"),
            ]
            for feature, task_id, depends, path in tasks:
                task_dir = features / f"{feature}-test" / "tasks"
                task_dir.mkdir(parents=True)
                (task_dir / f"{task_id}-test.md").write_text(
                    f"**Status:** Ready\n**Depends on:** {depends}\n\n## Changes\n- `{path}`\n",
                    encoding="utf-8")
            (features / "JAMES-007-test" / "JAMES-007-TASKS.md").write_text(
                "| Task | Depends on |\n| --- | --- |\n| JAMES-007-T01 | JAMES-008-T01 |\n", encoding="utf-8")
            bridge = features / "JAMES-008-test"
            bridge.mkdir()
            (bridge / "JAMES-008-TASKS.md").write_text(
                "| Task | Depends on |\n| --- | --- |\n| JAMES-008-T01 | JAMES-006-T01 |\n", encoding="utf-8")
            result = subprocess.run([sys.executable, "-I", str(PARALLEL), str(features)],
                                    capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("SAME FILE JAMES-004-T01 JAMES-005-T01: Package.swift", result.stdout)
            self.assertIn("PARALLEL JAMES-005-T01 JAMES-007-T01", result.stdout)
            self.assertNotIn("PARALLEL JAMES-004-T01 JAMES-007-T01", result.stdout)

    def test_copied_requirement_examples_do_not_warn(self) -> None:
        example = "- Example: The history lists North office with the status Active."
        tasks = {}
        for number in ("03", "04", "05"):
            task = GOOD_TASK.replace("**Status:** Ready", "**Status:** Draft").replace(
                f"{FID}-T02:", f"{FID}-T{number}:")
            tasks[f"{FID}-T{number}-part.md"] = task.replace("## Current state", f"{example}\n\n## Current state")
        _, output = self.check(tasks)
        self.assertNotIn("same text; move it to AGENTS.md: - Example: The history", output)

    def test_design_choice_output_is_limited_to_requested_tasks(self) -> None:
        clean_task = GOOD_TASK.replace(f"{FID}-T02:", f"{FID}-T03:").replace(
            f"**Depends on:** {FID}-T01", f"**Depends on:** {FID}-T02").replace(
            ", new]", "]").replace("[src: new]", f"[src: {FID}-R01]")
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            make_repo(root, {f"{FID}-T02-record-task-changes.md": GOOD_TASK,
                             f"{FID}-T03-archive.md": clean_task})
            result = subprocess.run(
                [sys.executable, "-I", str(SCRIPT), str(root / "docs"), "--root", folder,
                 "--new-choices", "--task", f"{FID}-T03"],
                capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("NEW CHOICES: 0.", result.stdout)
            self.assertNotIn(f"NEW {root}", result.stdout)

    def test_unknown_task_cannot_skip_the_design_check(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            make_repo(root, {f"{FID}-T02-record-task-changes.md": GOOD_TASK})
            result = subprocess.run(
                [sys.executable, "-I", str(SCRIPT), str(root / "docs"), "--root", folder,
                 "--new-choices", "--task", f"{FID}-T99"],
                capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn(f"unknown task IDs for --new-choices: {FID}-T99", result.stderr)
            self.assertNotIn("needs no model call", result.stdout)

    def test_text_in_three_tasks_warns(self) -> None:
        line = "\nUse only disposable synthetic fixtures and approved local runners in each test.\n"
        tasks = {}
        for number in ("03", "04", "05"):
            text = GOOD_TASK.replace("**Status:** Ready", "**Status:** Draft").replace(f"{FID}-T02:", f"{FID}-T{number}:")
            tasks[f"{FID}-T{number}-part.md"] = text.replace("## Goal\n", "## Goal\n" + line)
        code, output = self.check(tasks)
        self.assertIn("move it to AGENTS.md", output)



SYNC_MAP = f"""# {FID}-TASKS: Field history

**Status:** {{status}}
**Approved by:** Owner, 2026-12-03.

## Tasks

| Task | Title | Result | Covers | Depends on | Estimate | Tier | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {FID}-T01 | Table | Table exists. | {FID}-R01, {FID}-R03 | None | 30 min | t3 | Done |
| {FID}-T02 |  Record  | 2 rows saved. |  {{covers}}  | {FID}-T01 | 50 min | `t1` | Draft |
| {FID}-T03 | Archive | Archive row. | {FID}-R01 | {FID}-T02 | 30 min | t2 | Draft |

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| 2026-12-03 | First version. | New feature. |
"""


# Run the checker with --sync-map.
def sync(root: Path) -> tuple[int, str]:
    result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(root / "docs"), "--root", str(root), "--sync-map"],
                            capture_output=True, text=True, check=False)
    return result.returncode, result.stdout + result.stderr


class SyncMapTests(unittest.TestCase):
    """--sync-map copies Status, Covers, and Tier from the task file into the map, and reports conflicts."""

    def repo(self, folder: str, status: str = "Approved", covers: str = f"{FID}-R01, {FID}-R02",
             task: str = GOOD_TASK) -> tuple[Path, Path, Path]:
        root = Path(folder)
        make_repo(root, {f"{FID}-T02-record-task-changes.md": task})
        feature = root / "docs" / "milestones" / "milestone-1" / FOLDER
        map_path = feature / f"{FID}-TASKS.md"
        map_path.write_text(SYNC_MAP.format(status=status, covers=covers), encoding="utf-8")
        return root, map_path, feature / "tasks" / f"{FID}-T02-record-task-changes.md"

    def test_task_file_wins_and_other_cells_keep_their_format(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root, map_path, task_path = self.repo(folder)
            before_task = task_path.read_bytes()
            code, output = run(root)
            self.assertIn("the map does not agree with the task file", output)
            self.assertIn("Run check_tasks.py with --sync-map", output)
            code, output = sync(root)
            self.assertEqual(code, 0, output)
            self.assertIn(f"{FID}-T02 Tier `t1` -> t2", output)
            self.assertIn(f"{FID}-T02 Status Draft -> Ready", output)
            self.assertIn("SYNC: 2 map cells changed; 0 conflicts.", output)
            expected = SYNC_MAP.format(status="Approved", covers=f"{FID}-R01, {FID}-R02").replace(
                "| `t1` | Draft |", "| `t2` | Ready |")
            self.assertEqual(map_path.read_text(encoding="utf-8"), expected)
            self.assertEqual(task_path.read_bytes(), before_task)
            self.assertNotIn("does not agree", run(root)[1])

    def test_second_run_changes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root, map_path, _ = self.repo(folder, status="Draft", covers=f"{FID}-R01")
            sync(root)
            first = map_path.read_bytes()
            code, output = sync(root)
            self.assertIn("SYNC: 0 map cells changed; 0 conflicts.", output)
            self.assertEqual(map_path.read_bytes(), first)

    def test_draft_map_takes_covers_from_the_task_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root, map_path, _ = self.repo(folder, status="Draft", covers=f"{FID}-R01")
            code, output = sync(root)
            self.assertIn(f"{FID}-T02 Covers {FID}-R01 -> {FID}-R01, {FID}-R02", output)
            self.assertIn(f"|  {FID}-R01, {FID}-R02  |", map_path.read_text(encoding="utf-8"))

    def test_same_covers_in_another_order_is_not_a_change(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root, map_path, _ = self.repo(folder, covers=f"{FID}-R02, {FID}-R01")
            sync(root)
            self.assertIn(f"|  {FID}-R02, {FID}-R01  |", map_path.read_text(encoding="utf-8"))

    def test_approved_map_reports_a_change_of_scope(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root, map_path, _ = self.repo(folder, covers=f"{FID}-R01")
            code, output = sync(root)
            self.assertEqual(code, 1, output)
            self.assertIn("this is a change of scope", output)
            self.assertIn("SYNC: 2 map cells changed; 1 conflicts.", output)
            self.assertIn(f"|  {FID}-R01  |", map_path.read_text(encoding="utf-8"))
            self.assertEqual(output.count("this is a change of scope"), 1)

    def test_value_that_is_not_correct_is_reported_and_not_copied(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root, map_path, _ = self.repo(folder, task=GOOD_TASK.replace("**Tier:** t2.", "**Tier:** high."))
            code, output = sync(root)
            self.assertEqual(code, 1, output)
            self.assertIn("**Tier:** is missing or not correct, so --sync-map cannot copy it", output)
            self.assertIn("| `t1` |", map_path.read_text(encoding="utf-8"))

    def test_two_rows_for_one_task_are_a_conflict(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root, map_path, _ = self.repo(folder)
            text = map_path.read_text(encoding="utf-8")
            row = next(line for line in text.splitlines() if line.startswith(f"| {FID}-T02"))
            map_path.write_text(text.replace(row, row + "\n" + row), encoding="utf-8")
            before = map_path.read_bytes()
            code, output = sync(root)
            self.assertEqual(code, 1, output)
            self.assertIn(f"{FID}-T02 has 2 rows in the map", output)
            self.assertEqual(map_path.read_bytes(), before)

    def test_row_without_a_task_file_keeps_the_approved_values(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root, map_path, _ = self.repo(folder)
            sync(root)
            text = map_path.read_text(encoding="utf-8")
            self.assertIn(f"| {FID}-T03 | Archive | Archive row. | {FID}-R01 | {FID}-T02 | 30 min | t2 | Draft |", text)
            self.assertIn(f"| {FID}-T01 | Table | Table exists. | {FID}-R01, {FID}-R03 | None | 30 min | t3 | Done |", text)


if __name__ == "__main__":
    unittest.main()
