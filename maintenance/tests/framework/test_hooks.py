"""Tests for the Claude Code hooks.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks framework/hooks/hooks.py: the guard blocks the edits and the commands that the rules
do not allow, the guard blocks an interface edit until the agent reads the pattern register, a role agent cannot change or approve an Approved document, the after-edit
hook records each changed file, the stop gate blocks one time on a failed check, the integrity check reports a protected file that changed without an approved edit, and the missing-tool hook stops each tool call at a missing tool until the owner answers. Each test runs the hook as Claude Code runs it, in a temporary project folder.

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

    # Return the decision of the guard for one event: "block" (exit 2), "ask" (the owner confirms), or "allow".
    # Also return the reason that the guard gives.
    def verdict(self, event: dict) -> tuple[str, str]:
        code, output, error = self.hook("guard", event)
        if code == 2:
            return "block", error
        if output.strip():
            info = json.loads(output)["hookSpecificOutput"]
            self.assertEqual(info["hookEventName"], "PreToolUse")
            return info["permissionDecision"], info["permissionDecisionReason"]
        return "allow", ""

    # Return the decision of the guard for one file edit by one role.
    def decide(self, path: str, role: str = "", tool: str = "Write") -> str:
        event = {"tool_name": tool, "tool_input": {"file_path": path}}
        if role:
            event["agent_type"] = role
        return self.verdict(event)[0]

    # Return the decision of the guard for one Bash command by one role.
    def decide_command(self, command: str, role: str = "") -> str:
        event = {"tool_name": "Bash", "tool_input": {"command": command}}
        if role:
            event["agent_type"] = role
        return self.verdict(event)[0]

    # Install a skill with one checker script that fails when a file contains "BAD".
    def add_skill_with_checker(self) -> None:
        folder = self.project / ".agents" / "skills" / "python"
        (folder / "scripts").mkdir(parents=True)
        (folder / "SKILL.md").write_text("---\nname: python\n---\n", encoding="utf-8")
        (folder / "scripts" / "check_py_structure.py").write_text(
            "import sys\nsys.exit(1 if any('BAD' in open(p).read() for p in sys.argv[1:]) else 0)\n", encoding="utf-8")

    def test_role_agents_are_blocked_and_the_coordinator_is_asked_for_framework_files(self) -> None:
        for path in (".claude/hooks/checks.json", ".agents/skills/python/SKILL.md", ".agents/agents/developer/AGENT.md",
                     ".agents/agents/build_agents.py", ".claude/agents/reviewer.md", ".codex/agents/reviewer.toml"):
            self.assertEqual(self.decide(path, "developer"), "block", path)
            self.assertEqual(self.decide(path, "reviewer"), "block", path)
            self.assertEqual(self.decide(path), "ask", path)
        self.assertEqual(self.decide("config/.env", "developer"), "block")
        self.assertEqual(self.decide(".env.example"), "allow")
        self.assertEqual(self.decide("src/app.py"), "allow")

    def test_coordinator_is_asked_with_the_reason_for_an_agent_or_skill_file(self) -> None:
        decision, reason = self.verdict({"tool_name": "Edit", "tool_input": {"file_path": ".agents/skills/python/SKILL.md"}})
        self.assertEqual(decision, "ask")
        self.assertIn("agent or skill file", reason)
        self.assertIn("Confirm only if you asked for this change", reason)

    def test_secrets_files_are_closed_to_each_agent_including_the_coordinator(self) -> None:
        for role in ("", "developer", "qa"):
            for path in ("config/.env", ".env.production", "keys/server.pem", "id_rsa"):
                self.assertEqual(self.decide(path, role), "block", f"{role or 'main'} {path}")

    def test_a_role_agent_cannot_set_a_draft_document_to_approved(self) -> None:
        tasks = self.project / "docs" / "milestones" / "milestone-1" / "F1-login" / "F1-TASKS.md"
        tasks.parent.mkdir(parents=True)
        tasks.write_text("# F1 tasks\n\n**Status:** Draft\n\nThe map.\n", encoding="utf-8")
        path = "docs/milestones/milestone-1/F1-login/F1-TASKS.md"

        # A change to the text of a Draft is allowed. A change of the status to Approved or Done is not.
        other = {"file_path": path, "old_string": "The map.", "new_string": "The new map."}
        self.assertEqual(self.verdict({"tool_name": "Edit", "tool_input": other, "agent_type": "developer"})[0], "allow")
        for status in ("Approved", "Done"):
            change = {"file_path": path, "old_string": "**Status:** Draft", "new_string": f"**Status:** {status}"}
            self.assertEqual(self.verdict({"tool_name": "Edit", "tool_input": change, "agent_type": "developer"})[0], "block", status)
            self.assertEqual(self.verdict({"tool_name": "Edit", "tool_input": change})[0], "ask", status)
        multi = {"file_path": path, "edits": [{"old_string": "Draft", "new_string": "Approved"}]}
        self.assertEqual(self.verdict({"tool_name": "MultiEdit", "tool_input": multi, "agent_type": "developer"})[0], "block")

    def test_a_role_agent_cannot_write_a_new_document_that_is_already_approved(self) -> None:
        path = "docs/milestones/milestone-1/F2-export/F2-FEATURE.md"
        draft = {"file_path": path, "content": "# F2 export\n\n**Status:** Draft\n"}
        approved = {"file_path": path, "content": "# F2 export\n\n**Status:** Approved\n"}
        self.assertEqual(self.verdict({"tool_name": "Write", "tool_input": draft, "agent_type": "developer"})[0], "allow")
        self.assertEqual(self.verdict({"tool_name": "Write", "tool_input": approved, "agent_type": "developer"})[0], "block")
        self.assertEqual(self.verdict({"tool_name": "Write", "tool_input": approved})[0], "ask")

    def test_the_guard_reads_an_approved_document_in_the_worktree_that_holds_it(self) -> None:
        worktree = Path(os.path.realpath(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, worktree)
        record = self.project / ".git" / "worktrees" / "task-1"
        record.mkdir(parents=True)
        (record / "gitdir").write_text(str(worktree / ".git") + "\n", encoding="utf-8")
        relative = "docs/milestones/milestone-1/F1-login/F1-FEATURE.md"
        for root, status in ((self.project, "Draft"), (worktree, "Approved")):
            (root / relative).parent.mkdir(parents=True)
            (root / relative).write_text(f"# F1\n\n**Status:** {status}\n\nThe rules.\n", encoding="utf-8")

        # The main copy is Draft, so its edit is allowed. The worktree copy is Approved, so its edit is blocked.
        for root, expected in ((self.project, "allow"), (worktree, "block")):
            change = {"file_path": str(root / relative), "old_string": "The rules.", "new_string": "New rules."}
            event = {"tool_name": "Edit", "tool_input": change, "agent_type": "developer", "cwd": str(root)}
            self.assertEqual(self.verdict(event)[0], expected, str(root))

    def test_only_the_coordinator_can_edit_model_selection_after_a_confirm(self) -> None:
        self.assertEqual(self.decide(".agents/agents/models.json", tool="Edit"), "ask")
        for role in ("developer-t1", "reviewer", "qa"):
            self.assertEqual(self.decide(".agents/agents/models.json", role), "block")

    def test_settings_edits_by_the_coordinator_need_a_confirm_and_a_hooks_edit_says_so(self) -> None:
        for path in (".claude/settings.local.json", ".claude/settings.json"):
            original = {"permissions": {"deny": ["Read(.env)"]}, "hooks": {"Stop": []}}
            (self.project / path).write_text(json.dumps(original), encoding="utf-8")
            event = {"tool_name": "Edit", "tool_input": {
                "file_path": path, "old_string": '"deny":', "new_string": '"allow": ["Bash(ls)"], "deny":',
            }}
            # A permission change is a confirm, never a block, and it does not claim to change the hooks.
            decision, reason = self.verdict(event)
            self.assertEqual(decision, "ask", path)
            self.assertNotIn("changes the hooks", reason)
            for role in ("developer-t1", "reviewer"):
                self.assertEqual(self.verdict({**event, "agent_type": role})[0], "block", f"{role} {path}")
            # A MultiEdit that also changes a deny rule is still a confirm, never a block.
            edits = [{"old_string": '"deny":', "new_string": '"allow": ["Bash(ls)"], "deny":'},
                     {"old_string": '"Read(.env)"', "new_string": '"Read(.env.test)"'}]
            multi = {"tool_name": "MultiEdit", "tool_input": {"file_path": path, "edits": edits}}
            decision, reason = self.verdict(multi)
            self.assertEqual(decision, "ask", path)
            self.assertNotIn("changes the hooks", reason)
            # A change to the hooks is a confirm with a stronger reason.
            hooks_edit = {"tool_name": "Edit", "tool_input": {"file_path": path, "old_string": '"Stop"', "new_string": '"PreToolUse"'}}
            decision, reason = self.verdict(hooks_edit)
            self.assertEqual(decision, "ask", path)
            self.assertIn("changes the hooks", reason)
            # A Write that removes the hooks, and a text that is not valid settings, get the same reason.
            for content in (json.dumps({"permissions": original["permissions"]}), "not json"):
                decision, reason = self.verdict({"tool_name": "Write", "tool_input": {"file_path": path, "content": content}})
                self.assertEqual(decision, "ask", f"{path} {content[:12]}")
                self.assertIn("changes the hooks", reason)
            # A Write that keeps the hooks and changes only the permissions does not claim a hooks change.
            kept = json.dumps({**original, "permissions": {"allow": ["Bash(ls)"]}})
            decision, reason = self.verdict({"tool_name": "Write", "tool_input": {"file_path": path, "content": kept}})
            self.assertEqual(decision, "ask", path)
            self.assertNotIn("changes the hooks", reason)

    def test_charter_is_read_only_for_role_agents_and_free_for_the_coordinator(self) -> None:
        path = "docs/project/charter.md"
        for role in ("developer", "developer-t1", "reviewer", "qa", "security", "performance", "security-validator"):
            self.assertEqual(self.decide(path, role), "block", role)
        decision, reason = self.verdict({"tool_name": "Write", "tool_input": {"file_path": path}, "agent_type": "developer"})
        self.assertIn("Charter request", reason)
        self.assertEqual(self.decide(path), "allow")
        self.assertEqual(self.decide("docs/project/other.md", "developer"), "allow")

    # Write a pattern register with one Accepted row and one Provisional row.
    def add_register_with_accepted_row(self) -> Path:
        register = self.project / "docs" / "project" / "patterns.md"
        register.parent.mkdir(parents=True)
        register.write_text("# Pattern register\n\n| Need | Choice | Status | Source |\n| --- | --- | --- | --- |\n"
                            "| Dark theme | Yes | Accepted | Owner 2026-12-20 |\n"
                            "| Icons | Set A | Provisional | Code |\n", encoding="utf-8")
        return register

    def test_role_agent_cannot_add_change_or_remove_an_accepted_row(self) -> None:
        register = self.add_register_with_accepted_row()
        path = "docs/project/patterns.md"
        self.hook("after-read", {"tool_name": "Read", "tool_input": {"file_path": str(register)}, "agent_type": "developer"})
        edit = {"tool_name": "Edit", "agent_type": "developer", "tool_input": {"file_path": path}}
        # Change the choice or the source of an Accepted row.
        for old, new in (("| Dark theme | Yes | Accepted | Owner 2026-12-20 |", "| Dark theme | No | Accepted | Owner 2026-12-20 |"),
                         ("| Dark theme | Yes | Accepted | Owner 2026-12-20 |", "| Dark theme | Yes | Accepted | Code |"),
                         ("| Dark theme | Yes | Accepted | Owner 2026-12-20 |", "| Dark theme | Yes | Provisional | Owner 2026-12-20 |"),
                         ("| Dark theme | Yes | Accepted | Owner 2026-12-20 |\n", ""),
                         ("| Icons | Set A | Provisional | Code |", "| Icons | Set A | Accepted | Code |")):
            decision, reason = self.verdict({**edit, "tool_input": {**edit["tool_input"], "old_string": old, "new_string": new}})
            self.assertEqual(decision, "block", new)
            self.assertIn("Accepted", reason)
        # A Write that drops the Accepted row, and a Write that adds a new one.
        text = register.read_text(encoding="utf-8")
        for content in (text.replace("| Dark theme | Yes | Accepted | Owner 2026-12-20 |\n", ""),
                        text + "| Motion | None | Accepted | Owner |\n"):
            self.assertEqual(self.verdict({"tool_name": "Write", "agent_type": "developer",
                                           "tool_input": {"file_path": path, "content": content}})[0], "block")
        # A role agent can still change other rows and add new ones.
        for old, new in (("| Icons | Set A | Provisional | Code |", "| Icons | Set B | Found | Code |"),
                         ("| Icons | Set A | Provisional | Code |", "| Icons | Set A | Provisional | Code |\n| Toast | Bottom | Provisional | Code |")):
            self.assertEqual(self.verdict({**edit, "tool_input": {**edit["tool_input"], "old_string": old, "new_string": new}})[0], "allow", new)

    def test_coordinator_can_write_an_accepted_row(self) -> None:
        register = self.add_register_with_accepted_row()
        event = {"tool_name": "Edit", "tool_input": {"file_path": "docs/project/patterns.md",
                 "old_string": "| Icons | Set A | Provisional | Code |", "new_string": "| Icons | Set A | Accepted | Owner 2026-12-21 |"}}
        self.hook("after-read", {"tool_name": "Read", "tool_input": {"file_path": str(register)}})
        self.assertEqual(self.verdict(event)[0], "allow")

    def test_edit_in_a_registered_worktree_follows_the_rules_of_the_project(self) -> None:
        parent = Path(os.path.realpath(tempfile.mkdtemp()))
        try:
            worktree = parent / "task-x"
            (worktree / "src").mkdir(parents=True)
            registry = self.project / ".git" / "worktrees" / "task-x"
            registry.mkdir(parents=True)
            (registry / "gitdir").write_text(str(worktree / ".git") + "\n", encoding="utf-8")
            # The worktree is outside the project folder, but the project registered it.
            self.assertEqual(self.decide(str(worktree / "src" / "app.py"), "developer", "Edit"), "allow")
            self.assertEqual(self.decide(str(worktree / "src" / "app.py")), "allow")
            # The rules for roles and for the framework files apply inside the worktree too.
            self.assertEqual(self.decide(str(worktree / "tests" / "e2e" / "a.spec.ts"), "developer"), "block")
            self.assertEqual(self.decide(str(worktree / ".agents" / "skills" / "python" / "SKILL.md"), "developer"), "block")
            self.assertEqual(self.decide(str(worktree / ".agents" / "skills" / "python" / "SKILL.md")), "ask")
            self.assertEqual(self.decide(str(worktree / "config" / ".env")), "block")
            # A folder next to the worktree that nobody registered stays closed.
            (parent / "other").mkdir()
            self.assertEqual(self.decide(str(parent / "other" / "app.py")), "block")
            self.assertEqual(self.decide(str(parent / "other" / "app.py"), "developer"), "block")
        finally:
            shutil.rmtree(parent)

    def test_secrets_patterns_cover_each_env_file_except_the_examples(self) -> None:
        for path in (".env.development", ".env.test", "keys/cert.p12", "id_ecdsa"):
            self.assertEqual(self.edit(path), 2, path)
        for path in (".env.sample", ".env.template", ".env.local.example"):
            self.assertEqual(self.edit(path), 0, path)

    def test_block_and_ask_rules_ignore_letter_case(self) -> None:
        # On macOS and Windows, ".ENV" and ".env" are the same file.
        for path in (".ENV", "config/.Env.Production", "KEYS/Cert.P12"):
            self.assertEqual(self.decide(path), "block", path)
            self.assertEqual(self.decide(path, "developer"), "block", path)
        for path in (".CLAUDE/hooks/hooks.py", ".Agents/skills/python/SKILL.md"):
            self.assertEqual(self.decide(path, "developer"), "block", path)
            self.assertEqual(self.decide(path), "ask", path)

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
        self.assertEqual(self.edit("docs/milestones/milestone-1/DEMO-001-x/DEMO-001-QA.md", "developer"), 2)
        self.assertEqual(self.edit("tests/unit/test_app.py", "developer"), 0)

    def test_qa_and_security_edit_only_their_files(self) -> None:
        self.assertEqual(self.edit("tests/e2e/login.spec.ts", "qa"), 0)
        self.assertEqual(self.edit("docs/defects/DEMO-D01.md", "qa"), 0)
        self.assertEqual(self.edit("src/app.py", "qa", "Edit"), 2)
        self.assertEqual(self.edit("tests/security/auth.py", "qa"), 2)
        self.assertEqual(self.edit("tests/security/auth.py", "security"), 0)
        self.assertEqual(self.edit("src/app.py", "security", "MultiEdit"), 2)

    def test_apple_designer_edits_only_ux_and_run_records(self) -> None:
        self.assertEqual(self.edit("docs/milestones/milestone-1/DEMO-001-x/DEMO-001-UX.md", "apple-ui-designer"), 0)
        self.assertEqual(self.edit(".agents/runs/T01/notes.md", "apple-ui-designer"), 0)
        self.assertEqual(self.edit("Sources/Screen.swift", "apple-ui-designer"), 2)
        self.assertEqual(self.edit("tests/unit/test_app.py", "apple-ui-designer"), 2)

    def test_security_validator_edits_only_its_run_folder(self) -> None:
        self.assertEqual(self.edit(".agents/runs/T01/security-findings.md", "security-validator"), 0)
        self.assertEqual(self.edit(".agents/runs/T01/security-findings.md", "security-validator-t4"), 0)
        self.assertEqual(self.edit("src/app.py", "security-validator", "Edit"), 2)
        self.assertEqual(self.edit("tests/security/test_api.py", "security-validator"), 2)
        self.assertEqual(self.edit("docs/milestones/milestone-1/DEMO-001/DEMO-001-SEC.md", "security-validator"), 2)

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
        transcript = self.write_transcript(self.project / "t" / "agent-a1.jsonl", "Read docs/milestones/milestone-1/JAMES-004-x/tasks/JAMES-004-T02-a.md")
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

    def test_git_push_is_blocked_for_role_agents_and_asks_the_owner_for_the_coordinator(self) -> None:
        for command in ("git push", "cd src && git -C .. push origin main", "GIT_TRACE=1 git push -f", "git -c a=b push",
                        'bash -c "git push"', "env git push", "sudo -u root git push", "command git push", "xargs git push",
                        'eval "git push"', "if true; then git push; fi", "{ git push; }", "! git push", "timeout 10 git push",
                        'git -C "/tmp/a (b)" push', "git -c alias.p=push p", "echo $(git push)", "echo `git push`",
                        "echo 'git push' | sh", "echo git push | bash -s", "sh <<< 'git push'", "find . -exec git push \\;",
                        "xargs -n 1 git push", "git -calias.p=push p"):
            self.assertEqual(self.decide_command(command), "ask", command)
            self.assertEqual(self.decide_command(command, "developer"), "block", command)
            self.assertEqual(self.decide_command(command, "developer-t1"), "block", command)
        for command in ("git commit -m 'push it'", "git status", "echo push", 'git commit -m "x; git push docs"'):
            self.assertEqual(self.decide_command(command), "allow", command)
            self.assertEqual(self.decide_command(command, "developer"), "allow", command)

    def test_merge_release_publish_and_deploy_are_blocked_for_roles_and_ask_the_owner_for_the_coordinator(self) -> None:
        # A role agent that meets a permission prompt waits for an answer that nobody gives. It must get a block instead.
        for command in ("gh pr merge 5", "gh -R a/b pr merge 5 --squash", "gh release create v1.0", "npm publish", "npm publish --tag next",
                        "pnpm publish", "yarn publish", "vercel", "vercel --prod", "npx vercel", "npx --yes vercel deploy",
                        "netlify deploy --prod", "npx netlify deploy", "cd web && npm publish", 'bash -c "npm publish"',
                        "env CI=1 gh pr merge 5", "echo $(vercel)", "if true; then netlify deploy; fi"):
            self.assertEqual(self.decide_command(command), "ask", command)
            for role in ("developer", "developer-t1", "qa", "reviewer"):
                self.assertEqual(self.decide_command(command, role), "block", f"{role} {command}")
        for command in ("gh pr view 5", "gh pr list", "gh release list", "gh issue create --title x", "npm install", "npm run build",
                        "npm view publish", "netlify status", "echo vercel", 'git commit -m "npm publish"', "rg vercel docs",
                        "gh issue comment 5 --body 'pr merge'"):
            self.assertEqual(self.decide_command(command), "allow", command)
            self.assertEqual(self.decide_command(command, "developer"), "allow", command)

    def test_detector_installer_is_blocked_for_roles_and_asks_the_owner_for_the_coordinator(self) -> None:
        for command in ("npx unslop-anything", "npx unslop-anything --agent codex", "npx unslop-anything@3.5.0 hook", "npx --yes unslop-anything@3.5.0 --project",
                        "cd web && npx unslop-anything"):
            self.assertEqual(self.decide_command(command), "ask", command)
            self.assertEqual(self.decide_command(command, "developer"), "block", command)
        for command in ("npx --no-install unslop-anything detect src --fail-on noticeable",
                        "npx --yes unslop-anything@3.5.0 detect web --json",
                        "npm install --save-dev --save-exact --ignore-scripts unslop-anything@3.5.0",
                        "cat .unslop-anything/config.json", 'git commit -m "add unslop-anything"', "rg unslop-anything docs"):
            self.assertEqual(self.decide_command(command), "allow", command)
            self.assertEqual(self.decide_command(command, "developer"), "allow", command)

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

    def test_stop_gate_applies_the_fix_before_the_check_and_names_the_fixed_files(self) -> None:
        self.add_skill_with_checker()
        rules_file = self.project / ".claude" / "hooks" / "checks.json"
        rules = json.loads(rules_file.read_text(encoding="utf-8"))
        check = next(check for check in rules["checks"] if check["name"] == "Python structure")
        check["fix"] = ["{python}", "-c", "import pathlib, sys\nfor name in sys.argv[1:]:\n    path = pathlib.Path(name)\n"
                        "    path.write_text(path.read_text().replace('BAD', 'GOOD'))", "{files}"]
        rules_file.write_text(json.dumps(rules), encoding="utf-8")
        for name, text in (("app.py", "BAD = 1\n"), ("clean.py", "GOOD = 2\n")):
            (self.project / name).write_text(text, encoding="utf-8")
            self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": name}})
        code, output, error = self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})
        self.assertEqual(code, 0, error)
        self.assertEqual((self.project / "app.py").read_text(encoding="utf-8"), "GOOD = 1\n")
        message = json.loads(output)["systemMessage"]
        self.assertIn("Python structure fixed lint problems in app.py.", message)
        self.assertNotIn("clean.py", message)

    def test_stop_gate_skips_the_run_records_and_the_agent_logs(self) -> None:
        folder = self.project / ".agents" / "skills" / "docs-repository"
        (folder / "scripts").mkdir(parents=True)
        (folder / "SKILL.md").write_text("---\nname: docs-repository\n---\n", encoding="utf-8")
        (folder / "scripts" / "check_docs.py").write_text(
            "import sys\nsys.exit(1 if any('BAD' in open(p).read() for p in sys.argv[3:]) else 0)\n", encoding="utf-8")

        # A run record and an agent log are not deliverables, so the Documents check does not read them.
        for path in (".agents/runs/T01/notes.md", "agent-logs/notices.md"):
            (self.project / path).parent.mkdir(parents=True, exist_ok=True)
            (self.project / path).write_text("BAD\n", encoding="utf-8")
            self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": path}})
        code, _, error = self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})
        self.assertEqual(code, 0, error)

        # A document is a deliverable, so the same text fails the check.
        (self.project / "README.md").write_text("BAD\n", encoding="utf-8")
        self.hook("after-edit", {"tool_name": "Write", "tool_input": {"file_path": "README.md"}})
        code, _, error = self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})
        self.assertEqual(code, 2)
        self.assertIn("FAIL Documents", error)

    # Make the project a Git repository with one commit, and a skill file. Start the session with one guard call.
    def start_git_session(self) -> Path:
        require(self, shutil.which("git"), "git", "brew install git")
        skill = self.project / ".claude" / "skills" / "demo" / "SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("# Demo\n", encoding="utf-8")
        (self.project / ".gitignore").write_text(".claude/hooks/state/\n", encoding="utf-8")
        git = ["git", "-c", "user.name=test", "-c", "user.email=test@example.com"]
        for command in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "start"]):
            subprocess.run(git + command, cwd=self.project, check=True, capture_output=True)
        return skill

    # Return the integrity output of one main-session stop, or {} when the stop gate reports nothing.
    def integrity_stop(self) -> dict:
        code, output, error = self.hook("stop-gate", {"hook_event_name": "Stop", "stop_hook_active": False})
        self.assertEqual(code, 0, error)
        return json.loads(output) if output.strip() else {}

    def test_integrity_check_allows_an_approved_edit_of_a_skill_file(self) -> None:
        skill = self.start_git_session()
        self.hook("guard", {"tool_name": "Read", "tool_input": {"file_path": "x"}})
        skill.write_text("# Demo\nApproved.\n", encoding="utf-8")
        self.hook("after-edit", {"tool_name": "Edit", "tool_input": {"file_path": str(skill)}})
        self.assertEqual(self.integrity_stop(), {})

    def test_integrity_check_reports_a_skill_change_without_an_approved_edit_one_time(self) -> None:
        skill = self.start_git_session()
        self.hook("guard", {"tool_name": "Bash", "tool_input": {"command": "ls"}})
        with skill.open("a", encoding="utf-8") as handle:
            handle.write("Changed by a script.\n")
        result = self.integrity_stop()
        self.assertEqual(result.get("decision"), "block")
        self.assertIn(".claude/skills/demo/SKILL.md", result["reason"])
        self.assertIn("Tell the owner", result["reason"])
        self.assertIn(".claude/skills/demo/SKILL.md", result["systemMessage"])
        self.assertEqual(self.integrity_stop(), {})

    def test_integrity_check_reports_a_later_change_to_an_approved_file(self) -> None:
        skill = self.start_git_session()
        self.hook("guard", {"tool_name": "Read", "tool_input": {"file_path": "x"}})
        skill.write_text("# Demo\nApproved.\n", encoding="utf-8")
        self.hook("after-edit", {"tool_name": "Edit", "tool_input": {"file_path": str(skill)}})
        with skill.open("a", encoding="utf-8") as handle:
            handle.write("Changed by a script after the edit.\n")
        self.assertEqual(self.integrity_stop().get("decision"), "block")

    def test_integrity_check_ignores_a_change_from_before_the_session(self) -> None:
        skill = self.start_git_session()
        skill.write_text("# Demo\nChanged before the session.\n", encoding="utf-8")
        self.hook("guard", {"tool_name": "Read", "tool_input": {"file_path": "x"}})
        self.assertEqual(self.integrity_stop(), {})

    def test_integrity_check_reports_a_deleted_test_file_and_ignores_other_files(self) -> None:
        test_file = self.project / "tests" / "unit" / "test_app.py"
        test_file.parent.mkdir(parents=True)
        test_file.write_text("def test_app():\n    assert True\n", encoding="utf-8")
        self.start_git_session()
        self.hook("guard", {"tool_name": "Read", "tool_input": {"file_path": "x"}})
        test_file.unlink()
        (self.project / "notes.txt").write_text("Not a protected file.\n", encoding="utf-8")
        result = self.integrity_stop()
        self.assertIn("tests/unit/test_app.py", result.get("reason", ""))
        self.assertNotIn("notes.txt", result.get("reason", ""))

    def test_subagent_stop_does_not_run_the_integrity_check(self) -> None:
        skill = self.start_git_session()
        self.hook("guard", {"tool_name": "Read", "tool_input": {"file_path": "x"}})
        skill.write_text("# Demo\nChanged by a script.\n", encoding="utf-8")
        event = {"hook_event_name": "SubagentStop", "agent_type": "developer", "agent_id": "d1", "stop_hook_active": False}
        code, output, _ = self.hook("stop-gate", event)
        self.assertEqual((code, output.strip()), (0, ""))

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
        permissions = settings["permissions"]
        # The coordinator asks the owner to confirm each of these. A role agent is blocked by the guard hook.
        for rule in ("Bash(git push *)", "Bash(gh pr merge *)", "Bash(gh release create *)", "Bash(npm publish *)",
                     "Bash(vercel *)", "Bash(netlify deploy *)", "Edit(/.agents/agents/models.json)",
                     "Edit(/.claude/settings.local.json)", "Edit(/.claude/settings.json)", "Edit(/.claude/hooks/**)",
                     "Edit(/.agents/skills/**)", "Edit(/.agents/agents/*/**)"):
            self.assertIn(rule, permissions["ask"], rule)
            self.assertNotIn(rule, permissions["deny"], rule)
        # Secrets stay closed to each agent.
        for rule in ("Read(.env)", "Read(*.pem)", "Read(id_rsa)", "Read(~/.ssh/**)", "Read(~/.aws/**)"):
            self.assertIn(rule, permissions["deny"], rule)
        # No deny rule blocks an edit. A deny rule would block the coordinator when the owner asks for the change (issue 108).
        self.assertEqual([rule for rule in permissions["deny"] if not rule.startswith("Read(")], [])
        # A rule in "ask" wins over one in "allow", so no allow rule may hide behind an ask rule.
        self.assertEqual(set(permissions["allow"]) & set(permissions["ask"]), set())


if __name__ == "__main__":
    unittest.main()
