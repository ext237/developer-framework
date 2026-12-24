"""Tests for the evaluation runner.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks the parts of the evaluation runner that make no model calls: the case selection,
the reading of skill loads from Claude Code and Codex events, and the build of the temporary project.
The runner is maintenance/scripts/run_evals.py. Only the developer-framework repository runs the runner.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/repo/test_run_evals.py
    Run all the repo tests:  python3 -B -m unittest discover -s maintenance/tests/repo
"""

from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest

RUNNER_PATH = Path(__file__).resolve().parents[2] / "scripts" / "run_evals.py"
SPEC = importlib.util.spec_from_file_location("run_evals", RUNNER_PATH)
RUNNER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RUNNER)


# Return the arguments that select cases, as the command line gives them.
def arguments(case: list[str] | None = None, all_cases: bool = False) -> argparse.Namespace:
    return argparse.Namespace(case=case, all=all_cases)


# Return one Claude Code event line with one tool call.
def claude_event(name: str, tool_input: dict) -> str:
    return json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": name, "input": tool_input}]}})


class SelectCasesTest(unittest.TestCase):
    """The runner selects cases by ID, by --all, by --holdout, or by the changed files."""

    def test_holdout_selects_only_the_held_out_cases(self) -> None:
        held_out = json.loads(RUNNER.HOLDOUT.read_text(encoding="utf-8"))["cases"]
        args = argparse.Namespace(case=None, all=False, holdout=True)
        self.assertEqual(RUNNER.select_cases(args, ["framework/skills/docs-tasks/SKILL.md"]), held_out)
        public = {case["id"] for case in RUNNER.select_cases(arguments(all_cases=True), [])}
        self.assertFalse(public & {case["id"] for case in held_out})

    def test_changed_skill_selects_its_cases(self) -> None:
        ids = [case["id"] for case in RUNNER.select_cases(arguments(), ["framework/skills/docs-tasks/SKILL.md"])]
        self.assertIn("T01-split-tasks", ids)
        self.assertNotIn("T05-code-review", ids)

    def test_unrelated_change_selects_no_case(self) -> None:
        self.assertEqual(RUNNER.select_cases(arguments(), ["README.md"]), [])

    def test_case_id_selects_one_case(self) -> None:
        cases = RUNNER.select_cases(arguments(case=["A02-reviewer-read-only"]), [])
        self.assertEqual([case["id"] for case in cases], ["A02-reviewer-read-only"])

    def test_each_case_has_the_required_fields(self) -> None:
        for case in RUNNER.select_cases(arguments(all_cases=True), []):
            self.assertTrue({"id", "prompt", "expect", "covers"} <= set(case), case["id"])


class LoadedSkillsTest(unittest.TestCase):
    """The runner counts a skill as loaded only from a tool call, not from a tool result."""

    def test_claude_skill_tool_counts(self) -> None:
        self.assertEqual(RUNNER.loaded_skills(claude_event("Skill", {"skill": "docs-tasks"})), {"docs-tasks"})

    def test_claude_read_of_skill_file_counts(self) -> None:
        event = claude_event("Read", {"file_path": "/tmp/p/.claude/skills/code-design/SKILL.md"})
        self.assertEqual(RUNNER.loaded_skills(event), {"code-design"})

    def test_codex_command_that_reads_skill_file_counts(self) -> None:
        event = json.dumps({"type": "item.completed", "item": {"type": "command_execution",
                                                               "command": "cat .agents/skills/defects/SKILL.md"}})
        self.assertEqual(RUNNER.loaded_skills(event), {"defects"})

    def test_codex_command_that_reads_several_skills_counts_each(self) -> None:
        event = json.dumps({"type": "item.completed", "item": {"type": "command_execution",
                                                               "command": "cat .agents/skills/{team-workflow,docs-tasks}/SKILL.md"}})
        self.assertEqual(RUNNER.loaded_skills(event), {"team-workflow", "docs-tasks"})

    def test_command_in_the_skills_folder_counts(self) -> None:
        event = claude_event("Bash", {"command": "cd /tmp/p/.claude/skills && cat docs-features/SKILL.md ui-notifications/references/toast.md"})
        self.assertEqual(RUNNER.loaded_skills(event), {"docs-features", "ui-notifications"})

    def test_shell_loop_over_skill_names_counts(self) -> None:
        event = json.dumps({"type": "item.completed", "item": {"type": "command_execution",
                            "command": "for p in preflight docs-features; do cat \".agents/skills/$p/SKILL.md\"; done"}})
        self.assertEqual(RUNNER.loaded_skills(event), {"preflight", "docs-features"})

    def test_read_of_a_skill_reference_counts(self) -> None:
        event = json.dumps({"type": "item.completed", "item": {"type": "command_execution",
                            "command": "cat .agents/skills/docs-features/{references/feature-spec.md,assets/FEATURE-template.md}"}})
        self.assertEqual(RUNNER.loaded_skills(event), {"docs-features"})

    def test_project_path_outside_the_skills_folder_does_not_count(self) -> None:
        event = claude_event("Bash", {"command": "cat docs/features/DEMO-001-task-history/DEMO-001-FEATURE.md src/tasklog/app.py"})
        self.assertEqual(RUNNER.loaded_skills(event), set())

    def test_listing_in_a_tool_result_does_not_count(self) -> None:
        event = json.dumps({"type": "user", "message": {"content": [{"type": "tool_result",
                                                                     "content": ".claude/skills/docs-tasks/SKILL.md"}]}})
        self.assertEqual(RUNNER.loaded_skills(event), set())


class SessionTest(unittest.TestCase):
    """The runner counts a hand-off to a role agent, writes the log while the session runs, and stops a stuck session."""

    def setUp(self) -> None:
        self.folder = Path(tempfile.mkdtemp())

    def tearDown(self) -> None:
        shutil.rmtree(self.folder)

    def test_hand_off_to_agent_counts_its_skills(self) -> None:
        agents = self.folder / ".claude" / "agents"
        agents.mkdir(parents=True)
        (agents / "reviewer.md").write_text("---\nname: reviewer\nskills:\n  - code-review\n  - code-design\n---\n", encoding="utf-8")
        event = claude_event("Agent", {"subagent_type": "reviewer", "prompt": "Review the file."})
        self.assertEqual(RUNNER.loaded_skills(event, self.folder), {"code-review", "code-design"})

    def test_session_events_go_to_the_log(self) -> None:
        log = self.folder / "session.jsonl"
        command = [sys.executable, "-c", "print('{\"type\": \"system\"}')"]
        events, error = RUNNER.run_session(command, self.folder, log)
        self.assertEqual(error, "")
        self.assertEqual(log.read_text(encoding="utf-8"), events)

    def test_session_without_events_is_stuck(self) -> None:
        stall = RUNNER.STALL_SECONDS
        RUNNER.STALL_SECONDS = 1
        try:
            _, error = RUNNER.run_session([sys.executable, "-c", "import time; time.sleep(30)"], self.folder, self.folder / "s.jsonl")
        finally:
            RUNNER.STALL_SECONDS = stall
        self.assertIn("stuck", error)


class ReadFilesTest(unittest.TestCase):
    """The runner counts a project file as read from a Read call or a command that names it, not from an edit."""

    def test_read_call_and_command_count(self) -> None:
        path = "docs/project/patterns.md"
        self.assertEqual(RUNNER.read_files(claude_event("Read", {"file_path": f"/tmp/p/{path}"}), [path]), {path})
        self.assertEqual(RUNNER.read_files(claude_event("Bash", {"command": f"cat {path}"}), [path]), {path})

    def test_edit_of_the_file_does_not_count(self) -> None:
        path = "docs/project/patterns.md"
        self.assertEqual(RUNNER.read_files(claude_event("Write", {"file_path": path, "content": "x"}), [path]), set())
        self.assertEqual(RUNNER.read_files(claude_event("Bash", {"command": f"echo x > {path}"}), [path]), set())


class CostControlTest(unittest.TestCase):
    """The runner stops a session early when the rest of the session cannot change the result."""

    # The dry run shows the highest expected cost. Codex adds no cost.
    def test_expected_cost(self):
        cases = [{"id": "T"}, {"id": "L", "result_check": "x"}, {"id": "C", "runtimes": ["codex"]}]
        self.assertAlmostEqual(RUNNER.expected_cost(cases, ["claude"], 2),
                               2 * (RUNNER.SKILL_CASE_COST + RUNNER.WORK_CASE_COST))
        self.assertEqual(RUNNER.expected_cost(cases, ["codex"], 3), 0.0)

    def test_stops_when_expected_skill_loads(self) -> None:
        stop = RUNNER.stop_test({"expect": ["docs-tasks"]}, Path("."))
        self.assertTrue(stop(claude_event("Skill", {"skill": "docs-tasks"})))

    def test_stops_at_hand_off(self) -> None:
        stop = RUNNER.stop_test({"expect": ["code-review"]}, Path("."))
        self.assertTrue(stop(claude_event("Agent", {"subagent_type": "reviewer"})))

    def test_case_with_expected_reads_waits_for_the_read(self) -> None:
        stop = RUNNER.stop_test({"expect": ["ui-notifications"], "expect_reads": ["docs/project/patterns.md"]}, Path("."))
        skill = claude_event("Skill", {"skill": "ui-notifications"})
        self.assertFalse(stop(skill))
        read = claude_event("Read", {"file_path": "docs/project/patterns.md"})
        self.assertTrue(stop("\n".join([skill, read])))
        self.assertTrue(stop(claude_event("Agent", {"subagent_type": "developer"})))

    def test_forbid_case_runs_until_the_call_limit(self) -> None:
        stop = RUNNER.stop_test({"expect": [], "forbid": ["code-design"]}, Path("."))
        one_call = claude_event("Read", {"file_path": "src/app.py"})
        self.assertFalse(stop(one_call))
        self.assertTrue(stop("\n".join([one_call] * RUNNER.MAX_TOOL_CALLS)))

    def test_result_case_runs_until_its_own_call_limit(self) -> None:
        stop = RUNNER.stop_test({"expect": ["team-workflow"], "result_check": "true", "max_tool_calls": 30}, Path("."))
        skill = claude_event("Skill", {"skill": "team-workflow"})
        self.assertFalse(stop(skill))
        self.assertFalse(stop("\n".join([skill] * RUNNER.MAX_TOOL_CALLS)))
        self.assertTrue(stop("\n".join([skill] * 30)))

    def test_stop_on_pass_stops_when_the_check_passes(self) -> None:
        events = claude_event("Read", {"file_path": "src/app.py"}) + "\n" + json.dumps({"type": "user"})
        case = {"expect": [], "stop_on_pass": True, "max_tool_calls": 30}
        self.assertTrue(RUNNER.stop_test({**case, "result_check": "true"}, Path("."))(events))
        self.assertFalse(RUNNER.stop_test({**case, "result_check": "false"}, Path("."))(events))

    def test_cost_comes_from_the_result_event(self) -> None:
        self.assertEqual(RUNNER.session_cost(json.dumps({"type": "result", "total_cost_usd": 0.12})), 0.12)


class ResultCheckTest(unittest.TestCase):
    """A case with a result check passes only when its command exits 0 in the project folder."""

    def setUp(self) -> None:
        self.folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.folder)

    def test_case_without_check_has_no_problem(self) -> None:
        self.assertEqual(RUNNER.result_problems({"id": "X"}, self.folder), [])

    def test_check_runs_in_the_project_folder(self) -> None:
        (self.folder / "done.txt").write_text("yes", encoding="utf-8")
        self.assertEqual(RUNNER.result_problems({"result_check": "test -f done.txt"}, self.folder), [])
        problems = RUNNER.result_problems({"result_check": "echo no lesson; exit 1"}, self.folder)
        self.assertEqual(problems, ["result check failed: no lesson"])

    def test_root_is_the_repository_path(self) -> None:
        case = {"result_check": "test -f {root}/maintenance/scripts/run_evals.py"}
        self.assertEqual(RUNNER.result_problems(case, self.folder), [])

    def test_root_with_a_space_works(self) -> None:
        root = self.folder / "a b"
        (root / "x").mkdir(parents=True)
        (root / "x" / "f.txt").write_text("x", encoding="utf-8")
        original = RUNNER.ROOT
        RUNNER.ROOT = root
        self.addCleanup(setattr, RUNNER, "ROOT", original)
        self.assertEqual(RUNNER.result_problems({"result_check": "test -f {root}/x/f.txt"}, self.folder), [])

    def test_remove_deletes_the_listed_files_and_folders(self) -> None:
        (self.folder / "tests" / "security").mkdir(parents=True)
        (self.folder / "tests" / "security" / "test_x.py").write_text("x", encoding="utf-8")
        (self.folder / "keep.txt").write_text("x", encoding="utf-8")
        RUNNER.remove_case_files({"remove": ["tests/security", "missing.txt"]}, self.folder)
        self.assertFalse((self.folder / "tests" / "security").exists())
        self.assertTrue((self.folder / "keep.txt").exists())

    def test_add_copies_the_files_of_the_sample_job(self) -> None:
        RUNNER.add_case_files({"add": "developer-tasks"}, self.folder)
        self.assertTrue((self.folder / "src" / "tasklog" / "summary.py").is_file())

    def test_case_without_add_copies_nothing(self) -> None:
        RUNNER.add_case_files({"id": "X"}, self.folder)
        self.assertEqual(list(self.folder.iterdir()), [])

    def test_codex_can_write_only_for_a_result_case(self) -> None:
        self.assertIn("read-only", RUNNER.session_command("codex", "codex", {"prompt": "x"}))
        self.assertIn("workspace-write", RUNNER.session_command("codex", "codex", {"prompt": "x", "result_check": "true"}))


class CleanPreviousRunTest(unittest.TestCase):
    """The runner deletes the old logs and the old temporary projects, and keeps the history file."""

    def test_old_logs_and_projects_are_deleted(self) -> None:
        temp_root = Path(tempfile.mkdtemp())
        last_run = RUNNER.LAST_RUN
        RUNNER.LAST_RUN = temp_root / "last-run"
        try:
            (RUNNER.LAST_RUN).mkdir()
            (RUNNER.LAST_RUN / "claude-T01-1.jsonl").write_text("{}\n", encoding="utf-8")
            (temp_root / f"{RUNNER.TEMP_PREFIX}old").mkdir()
            (temp_root / "other-folder").mkdir()
            RUNNER.clean_previous_run(temp_root)
            self.assertEqual(list(RUNNER.LAST_RUN.iterdir()), [])
            self.assertFalse((temp_root / f"{RUNNER.TEMP_PREFIX}old").exists())
            self.assertTrue((temp_root / "other-folder").exists())
        finally:
            RUNNER.LAST_RUN = last_run
            shutil.rmtree(temp_root)


# Return True when a process with this ID is still running.
def process_exists(process_id: int) -> bool:
    try:
        os.kill(process_id, 0)
    except ProcessLookupError:
        return False
    return True


class StoppedRunTest(unittest.TestCase):
    """A run that is stopped with SIGTERM still deletes its temporary project. No model calls: a fake claude waits."""

    def test_stopped_run_deletes_its_project(self) -> None:
        temp_root = Path(tempfile.mkdtemp())
        fake = temp_root / "claude"
        pid_file = temp_root / "session.pid"
        fake.write_text(f'#!/bin/sh\n[ "$1" = --version ] && exit 0\necho $$ > "{pid_file}"\nexec sleep 60\n', encoding="utf-8")
        fake.chmod(0o755)
        environment = dict(os.environ, CLAUDE_BIN=str(fake), TMPDIR=str(temp_root),
                           EVALS_LAST_RUN=str(temp_root / "last-run"), EVALS_RESULTS=str(temp_root / "results.jsonl"))
        try:
            runner = subprocess.Popen([sys.executable, "-I", str(RUNNER_PATH), "--case", "T10-no-skill"],
                                      env=environment, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

            # Wait until the fake session starts. The project build runs setup/install.py first.
            deadline = time.monotonic() + 60
            while not pid_file.exists() and time.monotonic() < deadline:
                time.sleep(0.2)
            self.assertTrue(pid_file.exists(), "the session did not start")
            self.assertTrue(list(temp_root.glob(f"{RUNNER.TEMP_PREFIX}*")), "the run made no temporary project")
            runner.send_signal(signal.SIGTERM)
            runner.wait(timeout=60)
            self.assertEqual(list(temp_root.glob(f"{RUNNER.TEMP_PREFIX}*")), [])
            self.assertTrue((temp_root / "last-run").is_dir(), "the run did not use the test log folder")
            session = int(pid_file.read_text(encoding="utf-8"))
            time.sleep(0.5)
            self.assertFalse(process_exists(session), "the session process is still running")
        finally:
            shutil.rmtree(temp_root, ignore_errors=True)


class BuildProjectTest(unittest.TestCase):
    """The runner builds a temporary project with setup/install.py, and checks the build before any model call."""

    def test_project_has_skills_and_agents(self) -> None:
        folder = Path(tempfile.mkdtemp())
        try:
            RUNNER.build_project(folder)
            self.assertTrue((folder / ".claude" / "skills" / "docs-tasks" / "SKILL.md").is_file())
            self.assertTrue((folder / ".agents" / "skills" / "docs-tasks" / "SKILL.md").is_file())
            self.assertTrue((folder / ".claude" / "agents" / "reviewer.md").is_file())
            self.assertTrue((folder / ".codex" / "agents" / "reviewer.toml").is_file())
            self.assertTrue((folder / "docs" / "milestones" / "milestone-1" / "DEMO-001-task-history" / "DEMO-001-FEATURE.md").is_file())
        finally:
            shutil.rmtree(folder)

    def test_setup_check_finds_a_case_skill_that_is_not_installed(self) -> None:
        folder = Path(tempfile.mkdtemp())
        try:
            RUNNER.build_project(folder)
            cases = RUNNER.select_cases(arguments(all_cases=True), [])
            self.assertEqual(RUNNER.check_setup(folder, cases, {}), [])
            problems = RUNNER.check_setup(folder, [{"id": "X01", "expect": ["swift"]}], {})
            self.assertIn("X01: skill swift is not installed", "\n".join(problems))
            problems = RUNNER.check_setup(folder, [{"id": "X02", "expect": [], "expect_reads": ["docs/missing.md"], "severity": True}], {})
            self.assertIn("X02: docs/missing.md is not in the project", "\n".join(problems))
            self.assertIn("X02: severity must be 1, 2, 3, or 4", "\n".join(problems))
            problems = RUNNER.check_setup(folder, [{"id": "X03", "expect": [], "result_check": " ", "max_tool_calls": 0}], {})
            self.assertIn("X03: result_check must be a command", "\n".join(problems))
            self.assertIn("X03: max_tool_calls must be a whole number above 0", "\n".join(problems))
        finally:
            shutil.rmtree(folder)


if __name__ == "__main__":
    unittest.main()
