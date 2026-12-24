"""Tests for the setup install script.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the install script selects the correct skills, installs the correct files,
and keeps each file that a project changed. The install script is setup/install.py. The person or the agent
that sets up a project runs the install script from a copy of the developer-framework repository.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_install.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[3]
INSTALL_PATH = ROOT / "setup" / "install.py"
SPEC = importlib.util.spec_from_file_location("install", INSTALL_PATH)
INSTALL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(INSTALL)
CATALOG = json.loads((ROOT / "setup" / "catalog.json").read_text(encoding="utf-8"))


# A missing tool fails the test. The message names the tool and its install command, so that the owner can decide.
def require(test: unittest.TestCase, ready: object, tool: str, install: str) -> None:
    """Fail with MISSING DEPENDENCY when the tool is not ready."""
    if not ready:
        test.fail(f"MISSING DEPENDENCY: {tool}. The test did not run. Ask the owner to approve the install: {install}")


# Return a full set of valid answers for a Python command-line project.
def good_answers(**changes: object) -> dict:
    answers = json.loads((ROOT / "setup" / "answers-template.json").read_text(encoding="utf-8"))["answers"]
    answers.update(project_name="Demo", project_code="DEMO", runtimes=["claude", "codex"], languages=["python"], interfaces=["cli"],
                   owners={"merge": "Owner", "release": ""})
    answers.update(changes)
    return answers


class CatalogTest(unittest.TestCase):
    """The catalog names each skill in framework/skills/, and names no other skill."""

    def test_catalog_names_each_skill(self) -> None:
        known = {path.parent.name for path in (ROOT / "framework" / "skills").glob("*/SKILL.md")}
        named = set(CATALOG["core"]) | {skill for group in CATALOG["options"].values() for skills in group.values() for skill in skills}
        self.assertEqual(known - named, set(), "skills that no answer selects")
        self.assertEqual(named - known, set(), "catalog names with no skill folder")


class AnswersTest(unittest.TestCase):
    """The install script stops on a wrong answer, and selects the skills for each answer."""

    def test_ui_detector_line_follows_the_answer(self) -> None:
        web = INSTALL.agents_text(good_answers(interfaces=["web"], ui_detector="always"))
        self.assertIn("**Generic UI detector:** Run before each merge.", web)
        self.assertIn("**Generic UI detector:** Ask before each merge.", INSTALL.agents_text(good_answers(interfaces=["web"])))
        self.assertNotIn("Generic UI detector", INSTALL.agents_text(good_answers(interfaces=["cli"])))

    def test_wrong_ui_detector_value_is_a_problem(self) -> None:
        self.assertIn("ui_detector", "\n".join(INSTALL.check_answers(good_answers(ui_detector="sometimes"), CATALOG)))

    def test_good_answers_have_no_problems(self) -> None:
        self.assertEqual(INSTALL.check_answers(good_answers(), CATALOG), [])

    def test_wrong_answers_are_problems(self) -> None:
        answers = good_answers(project_code="demo", runtimes=["other"], languages=["cobol"], extra_skills=["none"])
        problems = "\n".join(INSTALL.check_answers(answers, CATALOG))
        for field in ("project_code", "runtimes", "languages", "extra_skills"):
            self.assertIn(field, problems)

    def test_charts_need_a_chart_level(self) -> None:
        problems = "\n".join(INSTALL.check_answers(good_answers(interfaces=["web"], features=["charts"]), CATALOG))
        self.assertIn("chart_level", problems)
        self.assertEqual(INSTALL.check_answers(good_answers(interfaces=["web"], features=["charts"], chart_level="svg"), CATALOG), [])

    def test_untracked_security_documents_are_ignored(self) -> None:
        tracks = {"features": True, "security_docs": False, "project": True, "defects": True, "incidents": False}
        block = INSTALL.gitignore_block(good_answers(git_tracks=tracks))
        self.assertIn(INSTALL.MILESTONE_SECURITY_DOCS, block)
        self.assertIn("docs/incidents/", block)
        self.assertNotIn(INSTALL.MILESTONE_SECURITY_DOCS, INSTALL.gitignore_block(good_answers()))

    def test_intake_documents_are_ignored_by_default(self) -> None:
        self.assertIn("docs/intake/", INSTALL.gitignore_block(good_answers()))
        tracks = {"features": True, "project": True, "defects": True, "incidents": False, "intake": True}
        self.assertNotIn("docs/intake/", INSTALL.gitignore_block(good_answers(git_tracks=tracks)))

    def test_framework_is_outside_git_by_default(self) -> None:
        self.assertIn("AGENTS.md", INSTALL.gitignore_block(good_answers()))

    def test_framework_outside_git_is_ignored(self) -> None:
        block = INSTALL.gitignore_block(good_answers(framework_in_git=False, runtimes=["codex"]))
        for path in (".agents/", ".codex/agents/", "AGENTS.md", INSTALL.DOCS_FOLDER):
            self.assertIn(path, block)
        self.assertNotIn(".claude/", block)
        self.assertEqual(INSTALL.gitattributes_block(good_answers(framework_in_git=False)), "")

    def test_warnings_file_is_ignored_also_when_git_tracks_the_framework(self) -> None:
        self.assertIn(INSTALL.WARNINGS_FILE, INSTALL.gitignore_block(good_answers(framework_in_git=True)).splitlines())
        self.assertIn(".agents/", INSTALL.gitignore_block(good_answers(framework_in_git=False)).splitlines())

    def test_own_claude_file_stays_in_git(self) -> None:
        answers = good_answers(framework_in_git=False)
        self.assertIn("CLAUDE.md", INSTALL.gitignore_block(answers).splitlines())
        self.assertNotIn("CLAUDE.md", INSTALL.gitignore_block(answers, own_claude_file=True).splitlines())

    def test_framework_in_git_is_left_out_of_zip_downloads(self) -> None:
        block = INSTALL.gitattributes_block(good_answers(framework_in_git=True))
        self.assertIn(".claude/skills export-ignore", block)
        self.assertIn("AGENTS.md export-ignore", block)
        self.assertNotIn(".claude/skills", INSTALL.gitignore_block(good_answers(framework_in_git=True)))
        self.assertEqual(INSTALL.gitattributes_block(good_answers(framework_in_git=True, framework_in_archives=True)), "")

    def test_option_adds_its_skills(self) -> None:
        skills = INSTALL.select_skills(good_answers(interfaces=["web"]), CATALOG)
        self.assertIn("web-testing", skills)
        self.assertIn("javascript", skills)
        self.assertNotIn("cli", skills)

    def test_apple_ui_and_web_ui_are_selected_by_interface(self) -> None:
        web_only = {"ui-design", "ui-notifications", "ui-components", "ui-navigation", "ui-motion", "ui-charts", "ui-hierarchy", "web-testing"}
        apple = good_answers(languages=["swift"], frameworks=["swiftui"], interfaces=["apple-app"], features=["charts", "tree-data"])
        selected = set(INSTALL.select_skills(apple, CATALOG))
        self.assertIn("apple-ui-design", selected)
        self.assertFalse(selected & web_only)
        self.assertNotIn("chart_level", "\n".join(INSTALL.check_answers(apple, CATALOG)))
        mixed = dict(apple, interfaces=["apple-app", "web"], chart_level="svg")
        selected = set(INSTALL.select_skills(mixed, CATALOG))
        self.assertTrue({"apple-ui-design", "ui-design", "ui-notifications", "ui-charts"} <= selected)
        cli = good_answers(languages=["swift"], interfaces=["cli"], features=["charts"])
        selected = set(INSTALL.select_skills(cli, CATALOG))
        self.assertIn("cli", selected)
        self.assertNotIn("apple-ui-design", selected)
        self.assertFalse(selected & web_only)

    def test_apple_patterns_do_not_use_web_defaults(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            project = Path(folder)
            apple = good_answers(languages=["swift"], frameworks=["swiftui"], interfaces=["apple-app"])
            plan = INSTALL.plan_patterns_file(project, apple)
            self.assertEqual(len(plan), 1)
            self.assertIn("Apple: system controls", plan[0][2])
            self.assertNotIn("<input", plan[0][2])
            self.assertNotIn("CSS", plan[0][2])
            self.assertNotIn("Generic UI detector", INSTALL.agents_text(apple))
            mixed = dict(apple, interfaces=["apple-app", "web"])
            self.assertNotIn("<input", INSTALL.plan_patterns_file(project, mixed)[0][2])

    def test_delivery_answers_add_containers_and_ci(self) -> None:
        self.assertNotIn("containers", INSTALL.select_skills(good_answers(), CATALOG))
        skills = INSTALL.select_skills(good_answers(delivery=["containers", "ci"]), CATALOG)
        self.assertIn("containers", skills)
        self.assertIn("ci", skills)
        self.assertIn("dependencies", skills)

    def test_defect_tracker_fills_agents_file(self) -> None:
        self.assertIn("**Bug reports after release:** Files in `docs/defects/`", INSTALL.agents_text(good_answers(defect_tracker="files")))
        text = INSTALL.agents_text(good_answers())
        self.assertIn("**Bug reports after release:** GitHub issues. Agents create issues after the owner approves each draft", text)
        self.assertIn("without asking", INSTALL.agents_text(good_answers(defect_tracker="github", issues_without_asking=True)))
        self.assertNotIn("[Files", text)

    def test_browser_support_fills_agents_file_for_web_projects_only(self) -> None:
        self.assertNotIn("Browser support", INSTALL.agents_text(good_answers()))
        text = INSTALL.agents_text(good_answers(interfaces=["web"]))
        self.assertIn("**Browser support:** Baseline Widely available", text)
        self.assertNotIn("[Baseline", text)
        text = INSTALL.agents_text(good_answers(frameworks=["wordpress"], browser_support="Baseline 2024"))
        self.assertIn("**Browser support:** Baseline 2024", text)

    def test_send_lessons_fills_agents_file(self) -> None:
        text = INSTALL.agents_text(good_answers())
        self.assertIn("**Framework lessons:** Sent. Agents send each Repeated lesson to the framework repository without asking", text)
        self.assertNotIn("[Sent, or", text)
        text = INSTALL.agents_text(good_answers(send_lessons=False))
        self.assertIn("**Framework lessons:** Kept in `docs/project/lessons.md`. Agents do not send them", text)

    def test_notice_issues_fills_agents_file(self) -> None:
        self.assertIn("**Owner notices:** In `agent-logs/notices.md`. The `team-workflow` skill", INSTALL.agents_text(good_answers()))
        self.assertIn("as GitHub issues with the label `agent-notice`", INSTALL.agents_text(good_answers(notice_issues=True)))
        problems = "\n".join(INSTALL.check_answers(good_answers(notice_issues="yes"), CATALOG))
        self.assertIn("notice_issues", problems)

    def test_send_lessons_must_be_true_or_false(self) -> None:
        problems = "\n".join(INSTALL.check_answers(good_answers(send_lessons="yes"), CATALOG))
        self.assertIn("send_lessons", problems)

    def test_unknown_defect_tracker_stops_the_install(self) -> None:
        problems = "\n".join(INSTALL.check_answers(good_answers(defect_tracker="jira"), CATALOG))
        self.assertIn("defect_tracker", problems)

    def test_excluded_skill_is_not_selected(self) -> None:
        self.assertNotIn("logging", INSTALL.select_skills(good_answers(exclude_skills=["logging"]), CATALOG))


class InstallTest(unittest.TestCase):
    """Each test installs into a temporary project folder with the install script, as a person runs it."""

    def setUp(self) -> None:
        self.project = Path(tempfile.mkdtemp())
        self.answers = self.project / ".agents" / "setup.json"
        self.answers.parent.mkdir()

    def tearDown(self) -> None:
        shutil.rmtree(self.project)

    # Write the answers and run the install script. Return the exit code and the output.
    def install(self, answers: dict, write: bool = True) -> tuple[int, str]:
        record = json.loads(self.answers.read_text(encoding="utf-8")) if self.answers.exists() else {}
        record["answers"] = answers
        self.answers.write_text(json.dumps(record), encoding="utf-8")
        command = [sys.executable, "-I", str(INSTALL_PATH), "--project", str(self.project)] + (["--write"] if write else [])
        result = subprocess.run(command, capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_plan_only_writes_nothing(self) -> None:
        code, output = self.install(good_answers(), write=False)
        self.assertEqual(code, 0, output)
        self.assertFalse((self.project / ".claude").exists())
        self.assertIn("plan only", output)

    def test_fresh_install_writes_skills_agents_and_record(self) -> None:
        code, output = self.install(good_answers())
        self.assertEqual(code, 0, output)
        self.assertTrue((self.project / ".claude" / "skills" / "cli" / "SKILL.md").is_file())
        self.assertTrue((self.project / ".agents" / "skills" / "cli" / "SKILL.md").is_file())
        self.assertFalse((self.project / ".claude" / "skills" / "web-testing").exists())
        self.assertTrue((self.project / ".claude" / "agents" / "reviewer.md").is_file())
        self.assertTrue((self.project / ".codex" / "agents" / "reviewer.toml").is_file())
        self.assertIn("**Project code:** DEMO", (self.project / "AGENTS.md").read_text(encoding="utf-8"))
        record = json.loads(self.answers.read_text(encoding="utf-8"))["installed"]
        self.assertIn(".agents/skills/cli/SKILL.md", record["files"])

    def test_guide_for_people_is_installed(self) -> None:
        self.install(good_answers())
        self.assertTrue((self.project / "framework-docs" / "working-with-agents.md").is_file())
        self.assertTrue((self.project / "framework-docs" / "manual.md").is_file())
        inventory = (self.project / "framework-docs" / "inventory.md").read_text(encoding="utf-8")
        self.assertIn("| `.agents/skills/` | The skills: ", inventory)
        self.assertIn("| `AGENTS.md` |", inventory)

    def test_codex_only_project_gets_no_claude_folder(self) -> None:
        code, output = self.install(good_answers(runtimes=["codex"]))
        self.assertEqual(code, 0, output)
        self.assertFalse((self.project / ".claude").exists())
        self.assertTrue((self.project / ".agents" / "skills" / "python" / "SKILL.md").is_file())

    def test_runtimes_have_no_default(self) -> None:
        problems = "\n".join(INSTALL.check_answers(good_answers(runtimes=[]), CATALOG))
        self.assertIn("runtimes", problems)

    def test_agent_files_name_no_path_on_this_computer(self) -> None:
        self.install(good_answers())
        for path in list((self.project / ".claude" / "agents").iterdir()) + list((self.project / ".codex" / "agents").iterdir()):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn(str(self.project), text, path.name)
            self.assertNotIn(str(ROOT), text, path.name)

    def test_update_keeps_a_changed_file(self) -> None:
        self.install(good_answers())
        changed = self.project / ".claude" / "skills" / "python" / "SKILL.md"
        changed.write_text(changed.read_text(encoding="utf-8") + "\nA project rule.\n", encoding="utf-8")
        code, output = self.install(good_answers())
        self.assertEqual(code, 0, output)
        self.assertIn("KEEP   .agents/skills/python/SKILL.md", output)
        self.assertIn("A project rule.", changed.read_text(encoding="utf-8"))

    def test_claude_file_imports_the_agents_file(self) -> None:
        code, output = self.install(good_answers())
        self.assertEqual(code, 0, output)
        self.assertEqual((self.project / "CLAUDE.md").read_text(encoding="utf-8"), "@AGENTS.md\n")
        self.assertIn("CLAUDE.md", (self.project / ".gitignore").read_text(encoding="utf-8"))

    def test_codex_only_project_gets_no_claude_file(self) -> None:
        self.install(good_answers(runtimes=["codex"]))
        self.assertFalse((self.project / "CLAUDE.md").exists())

    def test_project_claude_file_without_the_import_is_kept_with_a_note(self) -> None:
        (self.project / "CLAUDE.md").write_text("# Project notes\n", encoding="utf-8")
        code, output = self.install(good_answers())
        self.assertEqual(code, 0, output)
        self.assertEqual((self.project / "CLAUDE.md").read_text(encoding="utf-8"), "# Project notes\n")
        self.assertIn("NOTE   CLAUDE.md does not import AGENTS.md", output)

    def test_project_claude_file_with_the_import_gets_no_note(self) -> None:
        (self.project / "CLAUDE.md").write_text("@AGENTS.md\n\n# Project notes\n", encoding="utf-8")
        code, output = self.install(good_answers())
        self.assertEqual(code, 0, output)
        self.assertNotIn("does not import", output)

    def test_local_claude_file_also_needs_the_import(self) -> None:
        (self.project / "CLAUDE.local.md").write_text("My notes\n", encoding="utf-8")
        code, output = self.install(good_answers())
        self.assertEqual(code, 0, output)
        self.assertNotIn("does not import", output)
        (self.project / "CLAUDE.md").write_text("Team notes\n", encoding="utf-8")
        code, output = self.install(good_answers())
        self.assertIn("NOTE   CLAUDE.md, CLAUDE.local.md does not import AGENTS.md", output)

    def test_hooks_go_in_the_local_settings_when_the_framework_is_outside_git(self) -> None:
        code, output = self.install(good_answers(claude_hooks=True))
        self.assertEqual(code, 0, output)
        self.assertTrue((self.project / ".claude" / "hooks" / "hooks.py").is_file())
        self.assertTrue((self.project / ".claude" / "hooks" / "checks.json").is_file())
        settings = json.loads((self.project / ".claude" / "settings.local.json").read_text(encoding="utf-8"))
        self.assertIn("Stop", settings["hooks"])
        self.assertFalse((self.project / ".claude" / "settings.json").exists())
        gitignore = (self.project / ".gitignore").read_text(encoding="utf-8")
        self.assertIn(".claude/hooks/", gitignore)
        self.assertIn(".claude/settings.local.json", gitignore)

    def test_swift_permissions_follow_setup_answers(self) -> None:
        answers = good_answers(claude_hooks=True, languages=["swift"], source_dirs=["ClerkKit"])
        code, output = self.install(answers, write=False)
        self.assertEqual(code, 0, output)
        self.assertIn("ALLOW  Bash(swift test)", output)
        self.assertIn("ALLOW  Edit(/ClerkKit/**)", output)
        path = self.project / ".claude" / "settings.local.json"
        self.assertFalse(path.exists())
        code, output = self.install(answers)
        self.assertEqual(code, 0, output)
        settings = json.loads(path.read_text(encoding="utf-8"))
        template = json.loads((ROOT / "framework/hooks/settings-template.json").read_text(encoding="utf-8"))
        self.assertEqual(settings["permissions"]["deny"], template["permissions"]["deny"])
        self.assertEqual(settings["hooks"], template["hooks"])
        self.assertIn("Edit(/Package.swift)", settings["permissions"]["allow"])
        self.assertIn("Bash(swiftlint lint *)", settings["permissions"]["allow"])
        self.assertIn("Bash(swift-format format *)", settings["permissions"]["allow"])
        self.assertNotIn("Bash(swift *)", settings["permissions"]["allow"])
        self.assertIn("Edit(/Sources/**)", settings["permissions"]["allow"])
        code, output = self.install(good_answers(claude_hooks=True, languages=["python"]))
        self.assertEqual(code, 0, output)
        self.assertIn("UPDATE .claude/settings.local.json", output)
        settings = json.loads(path.read_text(encoding="utf-8"))
        self.assertNotIn("Bash(swift test)", settings["permissions"]["allow"])

    def test_hooks_go_in_the_shared_settings_when_the_framework_is_in_git(self) -> None:
        code, output = self.install(good_answers(claude_hooks=True, framework_in_git=True))
        self.assertEqual(code, 0, output)
        self.assertTrue((self.project / ".claude" / "settings.json").is_file())
        self.assertIn(".claude/hooks/state/", (self.project / ".gitignore").read_text(encoding="utf-8"))

    def test_pre_push_hook_is_installed_in_a_git_project(self) -> None:
        require(self, shutil.which("git"), "git", "brew install git")
        subprocess.run(["git", "init", "-q"], cwd=self.project, check=True)
        code, output = self.install(good_answers(pre_push_hook=True))
        self.assertEqual(code, 0, output)
        hook = self.project / ".git" / "hooks" / "pre-push"
        self.assertIn('CHECKS=".agents/skills/definition-of-done/scripts/merge_checks.py"', hook.read_text(encoding="utf-8"))
        self.assertTrue(os.access(hook, os.X_OK))

    def test_pre_commit_hook_runs_the_document_check(self) -> None:
        require(self, shutil.which("git"), "git", "brew install git")
        subprocess.run(["git", "init", "-q"], cwd=self.project, check=True)
        code, output = self.install(good_answers(pre_commit_hook=True))
        self.assertEqual(code, 0, output)
        hook = (self.project / ".git" / "hooks" / "pre-commit").read_text(encoding="utf-8")
        self.assertIn('CHECKER=".agents/skills/docs-repository/scripts/check_docs.py"', hook)
        self.assertIn('"$CHECKER" --root . --staged --strict', hook)

    def test_install_and_update_add_the_document_checkers(self) -> None:
        self.install(good_answers())
        skills = self.project / ".agents" / "skills"
        names = ("docs-repository/scripts/check_docs.py", "docs-tasks/scripts/check_tasks.py",
                 "asd-ste100/scripts/check_writing.py", "docs-features/scripts/check_feature_docs.py",
                 "docs-features/scripts/check_project_spec.py", "docs-repository/scripts/check_repo_docs.py")
        for name in names:
            self.assertTrue((skills / name).is_file(), name)
        # An existing project gets the new checker when setup runs again.
        (skills / "docs-repository" / "scripts" / "check_docs.py").unlink()
        code, output = self.install(good_answers())
        self.assertEqual(code, 0, output)
        self.assertTrue((skills / "docs-repository" / "scripts" / "check_docs.py").is_file())

    def test_project_pre_push_hook_is_kept(self) -> None:
        require(self, shutil.which("git"), "git", "brew install git")
        subprocess.run(["git", "init", "-q"], cwd=self.project, check=True)
        hook = self.project / ".git" / "hooks" / "pre-push"
        hook.parent.mkdir(parents=True, exist_ok=True)
        hook.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        code, output = self.install(good_answers(pre_push_hook=True))
        self.assertEqual(code, 0, output)
        self.assertIn("the project has its own hook", output)
        self.assertEqual(hook.read_text(encoding="utf-8"), "#!/bin/sh\nexit 0\n")

    def test_no_hooks_without_the_answer_or_without_claude(self) -> None:
        self.install(good_answers(claude_hooks=False))
        self.assertFalse((self.project / ".claude" / "hooks").exists())
        self.install(good_answers(claude_hooks=True, runtimes=["codex"]))
        self.assertFalse((self.project / ".claude" / "hooks").exists())

    def test_project_settings_are_kept_and_a_merge_file_is_written(self) -> None:
        own = self.project / ".claude" / "settings.local.json"
        own.parent.mkdir()
        own.write_text('{"permissions": {"allow": ["Bash(ls *)"]}}\n', encoding="utf-8")
        code, output = self.install(good_answers(claude_hooks=True))
        self.assertEqual(code, 0, output)
        self.assertIn("MERGE  .agents/claude-settings-framework.json", output)
        self.assertIn("Bash(ls *)", own.read_text(encoding="utf-8"))
        self.assertTrue((self.project / ".agents" / "claude-settings-framework.json").is_file())
        code, output = self.install(good_answers(claude_hooks=True))
        self.assertNotIn("MERGE  .agents/claude-settings-framework.json", output)

    def test_update_adds_allow_rules_to_existing_local_settings(self) -> None:
        package = self.project / "ClerkKit"
        package.mkdir()
        (package / "Package.swift").write_text("", encoding="utf-8")
        answers = good_answers(claude_hooks=True, languages=["swift"])
        settings = self.project / ".claude/settings.local.json"
        settings.parent.mkdir()
        original = {"permissions": {"deny": ["Read(.env)"]}, "hooks": {"Stop": []}, "model": "sonnet"}
        settings.write_text(json.dumps(original, indent=2), encoding="utf-8")
        code, output = self.install(answers, write=False)
        self.assertEqual(code, 0, output)
        self.assertIn("ALLOW+ Bash(swift test *)", output)
        self.assertEqual(json.loads(settings.read_text()), original)
        code, output = self.install(answers)
        self.assertEqual(code, 0, output)
        updated = json.loads(settings.read_text())
        allow = updated["permissions"].pop("allow")
        ask = updated["permissions"].pop("ask")
        self.assertIn("Edit(/ClerkKit/Sources/**)", allow)
        self.assertIn("Edit(/ClerkKit/Tests/**)", allow)
        self.assertIn("Bash(swift format --in-place *)", allow)
        self.assertIn("Edit(/.claude/settings.local.json)", ask)
        self.assertEqual(updated, original)
        code, output = self.install(answers, write=False)
        self.assertEqual(code, 0, output)
        self.assertNotIn("ALLOW+", output)

    def test_second_plan_with_hooks_has_no_change(self) -> None:
        self.install(good_answers(claude_hooks=True))
        code, output = self.install(good_answers(claude_hooks=True), write=False)
        self.assertEqual(code, 0, output)
        for action in ("ADD    .claude", "UPDATE", "REMOVE", "MERGE"):
            self.assertNotIn(action, output)

    def test_update_moves_old_framework_deny_rules_to_ask_and_keeps_secret_rules_denied(self) -> None:
        settings = self.project / ".claude/settings.local.json"
        settings.parent.mkdir()
        original = {"permissions": {"deny": ["Read(.env)", "Edit(.agents/agents/**)", "Edit(.claude/hooks/**)",
                                             "Bash(git push *)", "Read(~/.ssh/**)"],
                                    "ask": ["Bash(git fetch *)"]}, "hooks": {"Stop": []}}
        settings.write_text(json.dumps(original), encoding="utf-8")
        shared = settings.with_name("settings.json")
        shared.write_text(json.dumps(original), encoding="utf-8")
        answers = good_answers(claude_hooks=True)
        code, output = self.install(answers, write=False)
        self.assertEqual(code, 0, output)
        self.assertIn("PERMS  .claude/settings.local.json", output)
        self.assertIn("PERMS  .claude/settings.json", output)
        self.assertEqual(json.loads(settings.read_text()), original)
        code, output = self.install(answers)
        self.assertEqual(code, 0, output)
        updated = json.loads(settings.read_text())
        self.assertEqual(updated["hooks"], original["hooks"])
        template = json.loads((ROOT / "framework/hooks/settings-template.json").read_text(encoding="utf-8"))["permissions"]
        # The secret rules stay in deny. The old framework rules leave deny. The project's own ask rule stays first.
        self.assertEqual(updated["permissions"]["deny"], ["Read(.env)", "Read(~/.ssh/**)"])
        self.assertEqual(updated["permissions"]["ask"], ["Bash(git fetch *)", *template["ask"]])
        for rule in ("Edit(/.agents/agents/models.json)", "Edit(/.claude/settings.local.json)", "Bash(git push *)"):
            self.assertIn(rule, updated["permissions"]["ask"])
        for name in (".claude/settings.json", ".claude/settings.local.json"):
            moved = json.loads((self.project / name).read_text())["permissions"]["deny"]
            self.assertEqual(moved, ["Read(.env)", "Read(~/.ssh/**)"], name)
        self.assertNotIn("Edit(.agents/agents/**)", json.loads(shared.read_text())["permissions"]["deny"])
        code, output = self.install(answers, write=False)
        self.assertEqual(code, 0, output)
        self.assertNotIn("PERMS ", output)

    def test_removed_option_removes_its_skill_folder(self) -> None:
        self.install(good_answers())
        code, output = self.install(good_answers(interfaces=[]))
        self.assertEqual(code, 0, output)
        self.assertIn("REMOVE .agents/skills/cli/SKILL.md", output)
        self.assertFalse((self.project / ".claude" / "skills" / "cli").exists())
        self.assertTrue((self.project / ".claude" / "skills" / "python").is_dir())

    def test_existing_agents_file_is_not_overwritten(self) -> None:
        (self.project / "AGENTS.md").write_text("# Our rules\n", encoding="utf-8")
        code, output = self.install(good_answers())
        self.assertEqual(code, 0, output)
        self.assertEqual((self.project / "AGENTS.md").read_text(encoding="utf-8"), "# Our rules\n")
        self.assertIn("MERGE  .agents/AGENTS-framework.md", output)
        self.assertTrue((self.project / ".agents" / "AGENTS-framework.md").is_file())

    def test_web_project_gets_the_design_choices_one_time(self) -> None:
        code, output = self.install(good_answers(interfaces=["web"]))
        self.assertEqual(code, 0, output)
        register = self.project / "docs" / "project" / "patterns.md"
        text = register.read_text(encoding="utf-8")
        self.assertIn("| Control for on or off |", text)
        self.assertNotIn("Save the copy as", text)
        # The project owns the file. A second install keeps the project's choice.
        register.write_text("# Our choices\n", encoding="utf-8")
        self.install(good_answers(interfaces=["web"]))
        self.assertEqual(register.read_text(encoding="utf-8"), "# Our choices\n")

    def test_project_with_no_web_interface_gets_no_design_choices(self) -> None:
        self.install(good_answers())
        self.assertFalse((self.project / "docs" / "project" / "patterns.md").exists())

    def test_second_plan_has_no_change(self) -> None:
        self.install(good_answers())
        code, output = self.install(good_answers(), write=False)
        self.assertEqual(code, 0, output)
        for action in ("ADD    .", "UPDATE", "REMOVE", "MERGE", "KEEP"):
            self.assertNotIn(action, output)
        self.assertIn("ADD    0 skill files", output)

    def test_merged_agents_file_is_kept_until_the_framework_text_changes(self) -> None:
        (self.project / "AGENTS.md").write_text("# Our rules\n", encoding="utf-8")
        self.install(good_answers())
        (self.project / "AGENTS.md").write_text("# Our rules\n\nThe merged framework rules.\n", encoding="utf-8")
        code, output = self.install(good_answers())
        self.assertIn("KEEP   AGENTS.md", output)
        self.assertNotIn("MERGE", output)
        code, output = self.install(good_answers(project_name="New name"))
        self.assertIn("MERGE  .agents/AGENTS-framework.md", output)
        self.assertIn("The merged framework rules.", (self.project / "AGENTS.md").read_text(encoding="utf-8"))

    def test_changed_answers_update_an_unchanged_agents_file(self) -> None:
        self.install(good_answers())
        code, output = self.install(good_answers(project_name="New name"))
        self.assertIn("UPDATE AGENTS.md", output)
        self.assertIn("New name", (self.project / "AGENTS.md").read_text(encoding="utf-8"))

    def test_gitignore_block_is_written_one_time(self) -> None:
        (self.project / ".gitignore").write_text("build/\n", encoding="utf-8")
        self.install(good_answers())
        self.install(good_answers())
        text = (self.project / ".gitignore").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("build/\n"))
        self.assertEqual(text.count(INSTALL.BLOCK_START), 1)
        self.assertIn(".agents/\n", text)

    def test_project_attributes_are_kept_and_the_block_is_added(self) -> None:
        (self.project / ".gitattributes").write_text("* -text\n", encoding="utf-8")
        code, output = self.install(good_answers(editorconfig=True, gitattributes=True))
        self.assertEqual(code, 0, output)
        text = (self.project / ".gitattributes").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("* -text\n"))
        self.assertIn("* text=auto", text)
        self.assertTrue((self.project / ".editorconfig").is_file())
        self.install(good_answers(framework_in_archives=True))
        self.assertEqual((self.project / ".gitattributes").read_text(encoding="utf-8"), "* -text\n")

    def test_claude_skills_folder_is_a_link_to_the_one_copy(self) -> None:
        code, output = self.install(good_answers())
        self.assertEqual(code, 0, output)
        link = self.project / ".claude" / "skills"
        self.assertTrue(link.is_symlink())
        self.assertEqual(os.readlink(link), "../.agents/skills")
        self.assertTrue((link / "python" / "SKILL.md").is_file())
        record = json.loads(self.answers.read_text(encoding="utf-8"))["installed"]
        self.assertFalse([path for path in record["files"] if path.startswith(".claude/skills/")])

    def test_project_skill_in_claude_folder_gets_a_copy(self) -> None:
        own = self.project / ".claude" / "skills" / "our-skill"
        own.mkdir(parents=True)
        (own / "SKILL.md").write_text("Our skill.\n", encoding="utf-8")
        code, output = self.install(good_answers())
        self.assertEqual(code, 0, output)
        self.assertIn("Claude Code skills: copy", output)
        self.assertFalse((self.project / ".claude" / "skills").is_symlink())
        self.assertTrue((own / "SKILL.md").is_file())
        self.assertTrue((self.project / ".claude" / "skills" / "python" / "SKILL.md").is_file())

    def test_old_copy_install_changes_to_a_link(self) -> None:
        with mock.patch.object(INSTALL.os, "name", "nt"):
            self.assertEqual(INSTALL.claude_skills_mode(self.project, good_answers(), {}), "copy")
        answers = good_answers()
        skills = INSTALL.select_skills(answers, CATALOG)
        files = INSTALL.plan_files(self.project, INSTALL.managed_files(answers, skills, "copy"), {})
        INSTALL.apply(self.project, files, [])
        record = {"answers": answers, "installed": {"files": {relative: INSTALL.fingerprint(self.project / relative)
                                                              for _, relative, _ in files}}}
        self.answers.write_text(json.dumps(record), encoding="utf-8")
        code, output = self.install(answers)
        self.assertEqual(code, 0, output)
        self.assertIn("LINK   .claude/skills -> ../.agents/skills", output)
        self.assertTrue((self.project / ".claude" / "skills").is_symlink())

    def test_link_is_removed_when_claude_is_not_used(self) -> None:
        self.install(good_answers())
        code, output = self.install(good_answers(runtimes=["codex"]))
        self.assertEqual(code, 0, output)
        self.assertFalse(os.path.lexists(self.project / ".claude" / "skills"))
        self.assertTrue((self.project / ".agents" / "skills" / "python" / "SKILL.md").is_file())

    def test_wrong_answers_stop_the_install(self) -> None:
        code, output = self.install(good_answers(project_code=""))
        self.assertEqual(code, 2, output)
        self.assertFalse((self.project / ".claude").exists())


if __name__ == "__main__":
    unittest.main()
