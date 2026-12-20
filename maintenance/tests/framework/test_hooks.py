"""Tests for the Claude Code hooks.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks framework/hooks/hooks.py: the guard blocks the edits and the commands that the rules
do not allow, the guard blocks an interface edit until the agent reads the pattern register, the after-edit
hook records each changed file, the stop gate blocks one time on a failed check, and the missing-tool hook stops each tool call at a missing tool until the owner answers. Each test runs the hook as Claude Code runs it, in a temporary project folder.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_hooks.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
HOOKS = ROOT / "framework" / "hooks"


# A missing tool fails the test. The message names the tool and its install command, so that the owner can decide.
def require(test: unittest.TestCase, ready: object, tool: str, install: str) -> None:
    """Fail with MISSING DEPENDENCY when the tool is not ready."""
    if not ready:
        test.fail(f"MISSING DEPENDENCY: {tool}. The test did not run. Ask the owner to approve the install: {install}")


class HookTest(unittest.TestCase):
    """Each test copies the hooks into a temporary project, and sends the hook input on standard input."""

    def setUp(self) -> None:
        self.project = Path(os.path.realpath(tempfile.mkdtemp()))
        (self.project / ".claude" / "hooks").mkdir(parents=True)
        for name in ("hooks.py", "checks.json"):
            shutil.copy2(HOOKS / name, self.project / ".claude" / "hooks" / name)

    def tearDown(self) -> None:
        shutil.rmtree(self.project)

    # Run one hook with the event. Return the exit code, standard output, and standard error.
    def hook(self, name: str, event: dict) -> tuple[int, str, str]:
        event = {"cwd": str(self.project), "session_id": "s1", **event}
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(self.project)}
        result = subprocess.run([sys.executable, "-I", str(self.project / ".claude" / "hooks" / "hooks.py"), name],
                                input=json.dumps(event), capture_output=True, text=True, env=env, check=False)
        return result.returncode, result.stdout, result.stderr

    # Return the exit code of the guard for one file edit by one role.
    def edit(self, path: str, role: str = "", tool: str = "Write") -> int:
        event = {"tool_name": tool, "tool_input": {"file_path": path}}
        if role:
            event["agent_type"] = role
        return self.hook("guard", event)[0]

    # Install a skill with one checker script that fails when a file contains "BAD".
    def add_skill_with_checker(self) -> None:
        folder = self.project / ".agents" / "skills" / "python"
        (folder / "scripts").mkdir(parents=True)
        (folder / "SKILL.md").write_text("---\nname: python\n---\n", encoding="utf-8")
        (folder / "scripts" / "check_py_structure.py").write_text(
            "import sys\nsys.exit(1 if any('BAD' in open(p).read() for p in sys.argv[1:]) else 0)\n", encoding="utf-8")

    def test_framework_and_secrets_files_are_blocked_for_each_role(self) -> None:
        for role in ("", "developer"):
            self.assertEqual(self.edit(".claude/hooks/checks.json", role), 2)
            self.assertEqual(self.edit(".agents/skills/python/SKILL.md", role), 2)
            self.assertEqual(self.edit("config/.env", role), 2)
        self.assertEqual(self.edit(".env.example"), 0)
        self.assertEqual(self.edit("src/app.py"), 0)

    def test_only_the_coordinator_can_edit_model_selection(self) -> None:
        self.assertEqual(self.edit(".agents/agents/models.json", tool="Edit"), 0)
        for role in ("developer-t1", "reviewer", "qa"):
            self.assertEqual(self.edit(".agents/agents/models.json", role), 2)
        for path in (".agents/agents/developer/AGENT.md", ".agents/agents/build_agents.py"):
            self.assertEqual(self.edit(path), 2)

    def test_local_settings_edits_can_change_only_the_allow_list(self) -> None:
        path = ".claude/settings.local.json"
        original = {"permissions": {"deny": ["Read(.env)"]}, "hooks": {"Stop": []}}
        file = self.project / path
        file.write_text(json.dumps(original), encoding="utf-8")
        event = {"tool_name": "Edit", "tool_input": {
            "file_path": path, "old_string": '"deny":', "new_string": '"allow": ["Bash(ls)"], "deny":',
        }}
        self.assertEqual(self.hook("guard", event)[0], 0)
        self.assertEqual(self.hook("guard", {**event, "agent_type": "developer-t1"})[0], 2)
        self.assertEqual(self.hook("guard", {**event, "agent_type": "reviewer"})[0], 2)
        old = event["tool_input"].copy()
        edits = [{key: old[key] for key in ("old_string", "new_string")}]
        multi = {"tool_name": "MultiEdit", "tool_input": {"file_path": path, "edits": edits}}
        self.assertEqual(self.hook("guard", multi)[0], 0)
        edits.append({"old_string": '"Read(.env)"', "new_string": '"Read(.env.test)"'})
        self.assertEqual(self.hook("guard", multi)[0], 2)
        event["tool_input"].update(old_string='"Stop"', new_string='"PreToolUse"')
        self.assertEqual(self.hook("guard", event)[0], 2)
        event = {"tool_name": "Write", "tool_input": {
            "file_path": path, "content": json.dumps({**original, "permissions": {"allow": ["Bash(ls)"]}}),
        }}
        self.assertEqual(self.hook("guard", event)[0], 2)

    def test_secrets_patterns_cover_each_env_file_except_the_examples(self) -> None:
        for path in (".env.development", ".env.test", "keys/cert.p12", "id_ecdsa"):
            self.assertEqual(self.edit(path), 2, path)
        for path in (".env.sample", ".env.template", ".env.local.example"):
            self.assertEqual(self.edit(path), 0, path)

    def test_block_rules_ignore_letter_case(self) -> None:
        for path in (".CLAUDE/hooks/hooks.py", ".ENV", "config/.Env.Production", ".Agents/skills/python/SKILL.md"):
            self.assertEqual(self.edit(path), 2, path)

    def test_only_memory_and_plans_are_allowed_below_the_claude_home_folder(self) -> None:
        home = Path(tempfile.mkdtemp())
        try:
            (home / ".claude").mkdir()
            env = {**os.environ, "CLAUDE_PROJECT_DIR": str(self.project), "HOME": str(home)}
            for path, code in ((".claude/settings.json", 2), (".claude/hooks/x.py", 2), (".claude/skills/a/SKILL.md", 2),
                               (".claude/CLAUDE.md", 2), (".claude/projects/p/memory/note.md", 0), (".claude/plans/plan.md", 0)):
                event = {"cwd": str(self.project), "tool_name": "Write", "tool_input": {"file_path": str(home / path)}}
                result = subprocess.run([sys.executable, "-I", str(self.project / ".claude" / "hooks" / "hooks.py"), "guard"],
                                        input=json.dumps(event), capture_output=True, text=True, env=env, check=False)
                self.assertEqual(result.returncode, code, path)
        finally:
            shutil.rmtree(home)

    def test_guard_blocks_when_it_fails(self) -> None:
        self.assertEqual(self.hook("guard", {"tool_name": "Write", "tool_input": {"file_path": ["a", "b"]}})[0], 2)
        result = subprocess.run([sys.executable, "-I", str(self.project / ".claude" / "hooks" / "hooks.py"), "guard"],
                                input="not json", capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2)

    def test_edit_outside_the_project_is_blocked(self) -> None:
        outside = Path(tempfile.mkdtemp())
        try:
            self.assertEqual(self.edit(str(outside / "file.txt")), 2)
            self.assertEqual(self.hook("guard", {"tool_name": "Write", "tool_input": {"file_path": str(outside / "a")},
                                                 "scratchpad_dir": str(outside)})[0], 0)
        finally:
            shutil.rmtree(outside)

    def test_link_to_a_folder_outside_the_project_is_blocked(self) -> None:
        outside = Path(tempfile.mkdtemp())
        try:
            (self.project / "link").symlink_to(outside, target_is_directory=True)
            self.assertEqual(self.edit("link/file.txt"), 2)
        finally:
            shutil.rmtree(outside)

    def test_developer_cannot_edit_qa_and_security_tests(self) -> None:
        self.assertEqual(self.edit("tests/e2e/login.spec.ts", "developer"), 2)
        self.assertEqual(self.edit("tests/security/auth.py", "developer"), 2)
        self.assertEqual(self.edit("docs/features/DEMO-001-x/DEMO-001-QA.md", "developer"), 2)
        self.assertEqual(self.edit("tests/unit/test_app.py", "developer"), 0)

    def test_qa_and_security_edit_only_their_files(self) -> None:
        self.assertEqual(self.edit("tests/e2e/login.spec.ts", "qa"), 0)
        self.assertEqual(self.edit("docs/defects/DEMO-D01.md", "qa"), 0)
        self.assertEqual(self.edit("src/app.py", "qa", "Edit"), 2)
        self.assertEqual(self.edit("tests/security/auth.py", "qa"), 2)
        self.assertEqual(self.edit("tests/security/auth.py", "security"), 0)
        self.assertEqual(self.edit("src/app.py", "security", "MultiEdit"), 2)

    def test_security_validator_edits_only_its_run_folder(self) -> None:
        self.assertEqual(self.edit(".agents/runs/T01/security-findings.md", "security-validator"), 0)
        self.assertEqual(self.edit(".agents/runs/T01/security-findings.md", "security-validator-t4"), 0)
        self.assertEqual(self.edit("src/app.py", "security-validator", "Edit"), 2)
        self.assertEqual(self.edit("tests/security/test_api.py", "security-validator"), 2)
        self.assertEqual(self.edit("docs/features/DEMO-001/DEMO-001-SEC.md", "security-validator"), 2)

    def test_performance_edits_only_its_run_folder(self) -> None:
        self.assertEqual(self.edit(".agents/runs/T01/performance/bench.py", "performance"), 0)
        self.assertEqual(self.edit("src/app.py", "performance", "Edit"), 2)
        self.assertEqual(self.edit("tests/unit/test_app.py", "performance"), 2)

    def test_reviewer_edits_nothing(self) -> None:
        self.assertEqual(self.edit("src/app.py", "reviewer", "Edit"), 2)
        self.assertEqual(self.edit(".agents/runs/review.md", "reviewer"), 2)

    def test_tier_copy_has_the_rules_of_its_role(self) -> None:
        self.assertEqual(self.edit("src/app.py", "reviewer-t3", "Edit"), 2)
        self.assertEqual(self.edit("src/app.py", "developer-t1", "Edit"), 0)
        self.assertEqual(self.edit("tests/e2e/home.spec.ts", "developer-t3"), 2)

    # Write a transcript with one assistant message on 2 lines, and a second message.
    def write_transcript(self, path: Path, prompt: str) -> Path:
        usage = {"input_tokens": 10, "cache_creation_input_tokens": 100, "cache_read_input_tokens": 1000, "output_tokens": 5}
        lines = [
            {"type": "user", "timestamp": "2026-12-16T10:00:00.000Z", "message": {"role": "user", "content": prompt}},
            {"type": "assistant", "message": {"id": "m1", "model": "claude-haiku-5-5", "usage": usage}},
            {"type": "assistant", "message": {"id": "m1", "model": "claude-haiku-5-5", "usage": usage}},
            {"type": "assistant", "timestamp": "2026-12-16T10:00:01.500Z", "message": {"id": "m2", "model": "claude-haiku-5-5", "usage": usage}},
        ]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(json.dumps(line) for line in lines) + "\nnot json\n", encoding="utf-8")
        return path

    def test_usage_log_records_the_agent_task_and_tokens(self) -> None:
        transcript = self.write_transcript(self.project / "t" / "agent-a1.jsonl", "Read docs/features/JAMES-004-x/tasks/JAMES-004-T02-a.md")
        (transcript.with_suffix(".meta.json")).write_text('{"agentType": "developer-t1"}', encoding="utf-8")
        event = {"hook_event_name": "SubagentStop", "agent_type": "", "agent_id": "a1", "agent_transcript_path": str(transcript)}
        self.assertEqual(self.hook("usage-log", event)[0], 0)
        log = self.project / ".claude" / "hooks" / "state" / "usage.jsonl"
        record = json.loads(log.read_text(encoding="utf-8").splitlines()[-1])
        self.assertEqual((record["agent"], record["tier"], record["task"], record["agent_id"]), ("developer-t1", "t1", "JAMES-004-T02", "a1"))
        self.assertEqual(record["models"]["claude-haiku-5-5"], {"requests": 2, "input": 20, "cache_write": 200, "cache_read": 2000, "output": 10})
        self.assertEqual((record["start"], record["duration_ms"]), ("2026-12-16T10:00:00Z", 1500))
        self.assertNotIn("Read docs", log.read_text(encoding="utf-8"))

    def test_usage_log_never_blocks(self) -> None:
        event = {"hook_event_name": "Stop", "transcript_path": str(self.project / "missing.jsonl")}
        self.assertEqual(self.hook("usage-log", event)[0], 0)
        self.assertFalse((self.project / ".claude" / "hooks" / "state" / "usage.jsonl").exists())
        transcript = self.write_transcript(self.project / "main.jsonl", "Plan the work.")
        self.assertEqual(self.hook("usage-log", {"hook_event_name": "Stop", "transcript_path": str(transcript)})[0], 0)
        record = json.loads((self.project / ".claude" / "hooks" / "state" / "usage.jsonl").read_text(encoding="utf-8"))
        self.assertEqual((record["agent"], record["tier"], record["task"]), ("main", "", ""))

    def test_project_test_folders_replace_the_defaults(self) -> None:
        (self.project / ".agents").mkdir()
        (self.project / ".agents" / "hooks.json").write_text('{"qa_tests": ["e2e/**"]}', encoding="utf-8")
        self.assertEqual(self.edit("e2e/home.spec.ts", "developer"), 2)
        self.assertEqual(self.edit("e2e/home.spec.ts", "qa"), 0)
        self.assertEqual(self.edit("tests/e2e/home.spec.ts", "developer"), 0)

    def test_git_push_is_blocked_with_or_without_options(self) -> None:
        for command in ("git push", "cd src && git -C .. push origin main", "GIT_TRACE=1 git push -f", "git -c a=b push",
                        'bash -c "git push"', "env git push", "sudo -u root git push", "command git push", "xargs git push",
                        'eval "git push"', "if true; then git push; fi", "{ git push; }", "! git push", "timeout 10 git push",
                        'git -C "/tmp/a (b)" push', "git -c alias.p=push p", "echo $(git push)", "echo `git push`",
                        "echo 'git push' | sh", "echo git push | bash -s", "sh <<< 'git push'", "find . -exec git push \\;",
                        "xargs -n 1 git push", "git -calias.p=push p"):
            self.assertEqual(self.hook("guard", {"tool_name": "Bash", "tool_input": {"command": command}})[0], 2, command)
        for command in ("git commit -m 'push it'", "git status", "echo push", 'git commit -m "x; git push docs"'):
            self.assertEqual(self.hook("guard", {"tool_name": "Bash", "tool_input": {"command": command}})[0], 0, command)

    def test_detector_installer_is_blocked_and_detect_is_allowed(self) -> None:
        for command in ("npx unslop-anything", "npx unslop-anything --agent codex", "npx unslop-anything@3.5.0 hook", "npx --yes unslop-anything@3.5.0 --project",
                        "cd web && npx unslop-anything"):
            self.assertEqual(self.hook("guard", {"tool_name": "Bash", "tool_input": {"command": command}})[0], 2, command)
        for command in ("npx --no-install unslop-anything detect src --fail-on noticeable",
                        "npx --yes unslop-anything@3.5.0 detect web --json",
                        "npm install --save-dev --save-exact --ignore-scripts unslop-anything@3.5.0",
                        "cat .unslop-anything/config.json", 'git commit -m "add unslop-anything"', "rg unslop-anything docs"):
            self.assertEqual(self.hook("guard", {"tool_name": "Bash", "tool_input": {"command": command}})[0], 0, command)

    def test_other_tools_are_allowed(self) -> None:
        self.assertEqual(self.hook("guard", {"tool_name": "Read", "tool_input": {"file_path": "/etc/hosts"}})[0], 0)

    def test_after_edit_records_the_changed_file(self) -> None:
        (self.project / "app.py").write_text("x = 1\n", encoding="utf-8")
        code, _, error = self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "app.py"}, "agent_id": "a1"})
        self.assertEqual(code, 0, error)
        record = self.project / ".claude" / "hooks" / "state" / "s1" / "a1.txt"
        self.assertEqual(record.read_text(encoding="utf-8"), "app.py\n")

    # Make the pattern register in the project.
    def add_pattern_register(self) -> None:
        (self.project / "docs" / "project").mkdir(parents=True)
        (self.project / "docs" / "project" / "patterns.md").write_text("# Pattern register\n", encoding="utf-8")

    def test_interface_edit_is_allowed_when_the_project_has_no_pattern_register(self) -> None:
        self.assertEqual(self.edit("web/index.html"), 0)

    def test_interface_edit_is_blocked_until_the_pattern_register_is_read(self) -> None:
        self.add_pattern_register()
        code, _, error = self.hook("guard", {"tool_name": "Write", "tool_input": {"file_path": "web/index.html"}})
        self.assertEqual(code, 2)
        self.assertIn("docs/project/patterns.md", error)
        self.assertEqual(self.edit("src/app.py"), 0)
        self.assertEqual(self.edit("docs/project/patterns.md"), 0)
        read = {"tool_name": "Read", "tool_input": {"file_path": str(self.project / "docs/project/patterns.md")}}
        self.assertEqual(self.hook("after-read", read)[0], 0)
        self.assertEqual(self.edit("web/index.html"), 0)
        self.assertEqual(self.edit("web/app.css", tool="Edit"), 0)

    def test_pattern_register_read_counts_for_one_agent_only(self) -> None:
        self.add_pattern_register()
        read = {"tool_name": "Bash", "tool_input": {"command": "cat docs/project/patterns.md"}, "agent_id": "a1"}
        self.assertEqual(self.hook("after-read", read)[0], 0)
        edit = {"tool_name": "Write", "tool_input": {"file_path": "web/page.tsx"}}
        self.assertEqual(self.hook("guard", {**edit, "agent_id": "a1"})[0], 0)
        self.assertEqual(self.hook("guard", {**edit, "agent_id": "a2"})[0], 2)

    def test_pattern_register_read_is_not_a_changed_file_for_the_stop_gate(self) -> None:
        self.add_pattern_register()
        self.hook("after-read", {"tool_name": "Bash", "tool_input": {"command": "cat docs/project/patterns.md"}})
        self.assertEqual(self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})[0], 0)

    def test_only_a_read_program_in_bash_counts_as_a_read(self) -> None:
        self.add_pattern_register()
        edit = {"tool_name": "Write", "tool_input": {"file_path": "web/index.html"}}
        for command in ("ls docs/project/patterns.md", 'grep -r "docs/project/patterns.md" .',
                        "cat > docs/project/patterns.md <<EOF\nx\nEOF"):
            self.hook("after-read", {"tool_name": "Bash", "tool_input": {"command": command}, "agent_id": "a1"})
            self.assertEqual(self.hook("guard", {**edit, "agent_id": "a1"})[0], 2, command)
        self.hook("after-read", {"tool_name": "Bash", "tool_input": {"command": "cd docs/project && cat patterns.md"}, "agent_id": "a2"})
        self.assertEqual(self.hook("guard", {**edit, "agent_id": "a2"})[0], 0)

    def test_a_pipe_inside_quotes_does_not_split_the_command(self) -> None:
        self.add_pattern_register()
        edit = {"tool_name": "Write", "tool_input": {"file_path": "web/index.html"}}
        commands = ('grep "a|b" docs/project/patterns.md', "grep -E 'a|b' docs/project/patterns.md",
                    "grep -e a -e b docs/project/patterns.md", "sed -n 1,20p docs/project/patterns.md",
                    "awk '{print}' docs/project/patterns.md", "cat 2>&1 docs/project/patterns.md",
                    "cat docs/project/patterns.md &>/dev/null")
        for number, command in enumerate(commands):
            agent = f"pipe{number}"
            self.hook("after-read", {"tool_name": "Bash", "tool_input": {"command": command}, "agent_id": agent})
            self.assertEqual(self.hook("guard", {**edit, "agent_id": agent})[0], 0, command)

    def test_sed_in_place_on_the_pattern_register_is_not_a_read(self) -> None:
        self.add_pattern_register()
        edit = {"tool_name": "Write", "tool_input": {"file_path": "web/index.html"}}
        for number, command in enumerate(("sed -i s/a/b/ docs/project/patterns.md", "sed -i.bak s/a/b/ docs/project/patterns.md",
                                          "sed --in-place -e s/a/b/ docs/project/patterns.md", 'echo "x | y',
                                          "sed -I s/a/b/ docs/project/patterns.md", "sed --in-pl s/a/b/ docs/project/patterns.md",
                                          "awk -i inplace '{print}' docs/project/patterns.md")):
            agent = f"sed{number}"
            self.hook("after-read", {"tool_name": "Bash", "tool_input": {"command": command}, "agent_id": agent})
            self.assertEqual(self.hook("guard", {**edit, "agent_id": agent})[0], 2, command)

    def test_agent_that_writes_the_pattern_register_can_edit_interface_files(self) -> None:
        self.add_pattern_register()
        write = {"tool_name": "Write", "tool_input": {"file_path": "docs/project/patterns.md"}, "agent_id": "a1"}
        self.assertEqual(self.hook("after-edit", write)[0], 0)
        self.assertEqual(self.hook("guard", {"tool_name": "Write", "tool_input": {"file_path": "web/index.html"}, "agent_id": "a1"})[0], 0)

    def test_test_files_and_records_do_not_need_the_pattern_register(self) -> None:
        self.add_pattern_register()
        self.assertEqual(self.edit("tests/fixtures/page.html", "qa"), 0)
        self.assertEqual(self.edit("tests/e2e/page.html", "qa"), 0)
        self.assertEqual(self.edit("web/page.html", "developer"), 2)

    def test_project_interface_files_replace_the_defaults(self) -> None:
        self.add_pattern_register()
        (self.project / ".agents").mkdir()
        (self.project / ".agents" / "hooks.json").write_text('{"ui_files": ["templates/**"]}', encoding="utf-8")
        self.assertEqual(self.edit("web/index.html"), 0)
        self.assertEqual(self.edit("templates/page.php"), 2)

    def test_stop_gate_allows_a_stop_with_no_changed_files(self) -> None:
        self.assertEqual(self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})[0], 0)

    def test_stop_gate_blocks_one_time_then_reports_needs_review(self) -> None:
        self.add_skill_with_checker()
        (self.project / "app.py").write_text("BAD = 1\n", encoding="utf-8")
        self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "app.py"}})
        code, _, error = self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})
        self.assertEqual(code, 2)
        self.assertIn("FAIL Python structure", error)
        code, output, _ = self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": True})
        self.assertEqual(code, 0)
        self.assertIn("needs-review", json.loads(output)["systemMessage"])
        last = json.loads((self.project / ".claude" / "hooks" / "state" / "last-check.json").read_text(encoding="utf-8"))
        self.assertEqual(last["status"], "needs-review")

    def test_stop_gate_passes_after_the_fix(self) -> None:
        self.add_skill_with_checker()
        (self.project / "app.py").write_text("GOOD = 1\n", encoding="utf-8")
        self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "app.py"}})
        code, _, error = self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})
        self.assertEqual(code, 0, error)

    def test_missing_program_stops_the_work_and_runs_no_check(self) -> None:
        self.add_skill_with_checker()
        (self.project / "pyproject.toml").write_text('[project]\nname = "demo"\nversion = "0"\n', encoding="utf-8")
        (self.project / "app.py").write_text("BAD = 1\n", encoding="utf-8")
        self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "app.py"}})
        env_path = os.environ["PATH"]
        os.environ["PATH"] = os.path.dirname(sys.executable)
        try:
            code, _, error = self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})
        finally:
            os.environ["PATH"] = env_path
        self.assertEqual(code, 2)
        self.assertIn("STOPPED. No check ran, because a tool is missing", error)
        self.assertIn("Do you want to install it, or should I?", error)
        self.assertIn("(needed by: Ruff lint)", error)
        self.assertNotIn("FAIL Python structure", error)

    def test_missing_config_file_is_not_run_and_does_not_block(self) -> None:
        self.add_skill_with_checker()
        (self.project / "app.py").write_text("GOOD = 1\n", encoding="utf-8")
        self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "app.py"}})
        code, output, _ = self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})
        self.assertEqual(code, 0)
        self.assertIn("NOT RUN Ruff lint", json.loads(output)["systemMessage"])

    def test_subagent_stop_checks_only_the_files_of_that_agent(self) -> None:
        self.add_skill_with_checker()
        (self.project / "bad.py").write_text("BAD = 1\n", encoding="utf-8")
        (self.project / "good.py").write_text("GOOD = 1\n", encoding="utf-8")
        self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "bad.py"}, "agent_id": "a1"})
        self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "good.py"}, "agent_id": "a2"})
        event = {"hook_event_name": "SubagentStop", "agent_type": "developer", "stop_hook_active": False}
        self.assertEqual(self.hook("stop-gate", {**event, "agent_id": "a2"})[0], 0)
        self.assertEqual(self.hook("stop-gate", {**event, "agent_id": "a1"})[0], 2)

    def test_reviewer_stop_is_not_gated(self) -> None:
        self.add_skill_with_checker()
        (self.project / "bad.py").write_text("BAD = 1\n", encoding="utf-8")
        self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "bad.py"}, "agent_id": "r1"})
        event = {"hook_event_name": "SubagentStop", "agent_type": "reviewer", "agent_id": "r1", "stop_hook_active": False}
        self.assertEqual(self.hook("stop-gate", event)[0], 0)

    def test_python_file_is_formatted_after_the_edit(self) -> None:
        require(self, shutil.which("ruff"), "ruff", "brew install ruff")
        require(self, shutil.which("uv"), "uv", "brew install uv")
        self.add_skill_with_checker()
        (self.project / "pyproject.toml").write_text('[project]\nname = "demo"\nversion = "0"\n', encoding="utf-8")
        (self.project / "app.py").write_text("x=[1,2]\n", encoding="utf-8")
        code, _, error = self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "app.py"}})
        self.assertEqual(code, 0, error)
        self.assertEqual((self.project / "app.py").read_text(encoding="utf-8"), "x = [1, 2]\n")

    # Send one Bash result to the missing-tool hook. Return the exit code and standard error.
    def bash_result(self, command: str, stdout: str) -> tuple[int, str]:
        event = {"hook_event_name": "PostToolUse", "tool_name": "Bash", "tool_input": {"command": command},
                 "tool_response": {"stdout": stdout, "stderr": ""}}
        code, _, error = self.hook("missing-tool", event)
        return code, error

    # Return the exit code of the missing-tool hook before one tool call.
    def before_tool(self, tool: str) -> int:
        return self.hook("missing-tool", {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": {}})[0]

    def test_missing_tool_stops_each_tool_call_until_the_owner_answers(self) -> None:
        output = "STOPPED: no check ran.\n  MISSING DEPENDENCY ruff (needed by the framework checks): brew install ruff\n"
        code, error = self.bash_result("python3 -I maintenance/scripts/run_checks.py", output)
        self.assertEqual(code, 2)
        self.assertIn("Stop all work now", error)
        self.assertIn("MISSING DEPENDENCY ruff", error)
        for tool in ("Bash", "Read", "WebFetch", "Agent", "Write"):
            self.assertEqual(self.before_tool(tool), 2, tool)
        self.assertEqual(self.before_tool("AskUserQuestion"), 0)
        self.assertEqual(self.hook("missing-tool", {"hook_event_name": "UserPromptSubmit", "prompt": "install them"})[0], 0)
        self.assertEqual(self.before_tool("Bash"), 0)

    def test_missing_tool_finds_a_failed_unit_test(self) -> None:
        output = "AssertionError: MISSING DEPENDENCY: php. The test did not run.\n"
        self.assertEqual(self.bash_result("python3 -m unittest discover", output)[0], 2)

    def test_missing_tool_finds_a_failed_command(self) -> None:
        # A command that exits non-zero gives PostToolUseFailure, with the output in "error".
        error = ("Exit code 3\nPRE-PUSH STOPPED: no check ran. 1 tool(s) are missing:\n"
                 "  MISSING DEPENDENCY gitleaks (needed by: Secret scan (Gitleaks)): brew install gitleaks\n")
        event = {"hook_event_name": "PostToolUseFailure", "tool_name": "Bash",
                 "tool_input": {"command": "python3 -I merge_checks.py --base main"}, "error": error}
        code, _, stderr = self.hook("missing-tool", event)
        self.assertEqual(code, 2)
        self.assertIn("MISSING DEPENDENCY gitleaks", stderr)
        self.assertEqual(self.before_tool("Bash"), 2)

    def test_missing_tool_line_without_a_stop_line_is_ignored(self) -> None:
        # Such as "git log -p" of a document that quotes the line.
        output = "+  MISSING DEPENDENCY gitleaks: brew install gitleaks\n  MISSING DEPENDENCY uv: brew install uv\n"
        self.assertEqual(self.bash_result("git log -p", output)[0], 0)
        self.assertEqual(self.before_tool("Bash"), 0)

    def test_missing_tool_ignores_a_search_or_a_project_file(self) -> None:
        (self.project / "manual.md").write_text("  MISSING DEPENDENCY gitleaks: brew install gitleaks\n", encoding="utf-8")
        self.assertEqual(self.bash_result("cat manual.md", "  MISSING DEPENDENCY gitleaks: brew install gitleaks\n")[0], 0)
        found = 'run_checks.py:162:  print(f"  MISSING DEPENDENCY {name}")\n'
        self.assertEqual(self.bash_result("grep -rn DEPENDENCY .", found)[0], 0)
        self.assertEqual(self.bash_result("ls", "README.md\n")[0], 0)
        self.assertEqual(self.before_tool("Bash"), 0)

    def test_stop_gate_records_the_missing_tool_stop(self) -> None:
        self.add_skill_with_checker()
        (self.project / "pyproject.toml").write_text('[project]\nname = "demo"\nversion = "0"\n', encoding="utf-8")
        (self.project / "app.py").write_text("BAD = 1\n", encoding="utf-8")
        self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "app.py"}})
        env_path = os.environ["PATH"]
        os.environ["PATH"] = os.path.dirname(sys.executable)
        try:
            self.assertEqual(self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})[0], 2)
        finally:
            os.environ["PATH"] = env_path
        self.assertEqual(self.before_tool("Bash"), 2)

    def test_settings_template_starts_each_hook(self) -> None:
        settings = json.loads((HOOKS / "settings-template.json").read_text(encoding="utf-8"))
        commands = json.dumps(settings["hooks"])
        self.assertIn("UserPromptSubmit", settings["hooks"])
        for name in ("guard", "after-edit", "after-read", "stop-gate", "missing-tool"):
            self.assertIn(f'hooks.py\\" {name}', commands)
        self.assertIn("Bash(git push *)", settings["permissions"]["deny"])


if __name__ == "__main__":
    unittest.main()
