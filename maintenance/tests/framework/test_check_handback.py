"""Tests for the hand-back checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the hand-back checker rejects a lazy question, a lazy escalation, and a false Done result.
The checker is framework/skills/team-workflow/scripts/check_handback.py. The rules are in
framework/skills/docs-tasks/references/tiers.md, "Questions and escalation claims".

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_handback.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[3] / "framework" / "skills" / "team-workflow" / "scripts" / "check_handback.py"

TASK = """# DEMO-001-T02: Save the title

**Status:** In progress
**Tier:** t0. One file. Changes gives each function.

## Changes

- `src/save.py`: `save_task(title: str) -> int`. Save the task with its title.

## Errors

None.

## Questions

{questions}

## Work log
"""

ENTRY = '**Q{n}** (t0, 2026-12-15) Gap: "Save the task with its title." No result for an empty title.\nAnswer (coordinator): Return 422.\n'


# Return a hand-back with the given fields.
def handback(result: str, gap: str = "None", question: str = "None", claim: str = "None", evidence: str = "None") -> str:
    return (f"**Agent:** developer\n**Result:** {result}\n**Gap:** {gap}\n**Question:** {question}\n"
            f"**Claim:** {claim}\n**Evidence:** {evidence}\n**Tested commit:** abc1234\n")


# Return the lines of a Claude Code session file with the given Bash commands.
def claude_session(commands: list[str]) -> str:
    lines = [{"type": "user", "message": {"role": "user", "content": "DEMO-001-T02"}}]
    for number, command in enumerate(commands):
        content = [{"type": "tool_use", "id": f"t{number}", "name": "Bash", "input": {"command": command}}]
        lines.append({"type": "assistant", "message": {"id": f"m{number}", "content": content}})
    return "\n".join(json.dumps(line) for line in lines)


# Return the lines of a Codex session file with the given shell commands.
def codex_session(commands: list[str]) -> str:
    lines = [{"type": "response_item", "payload": {"type": "function_call", "name": "shell",
                                                   "arguments": json.dumps({"command": ["bash", "-lc", command]})}}
             for command in commands]
    return "\n".join(json.dumps(line) for line in lines)


class HandbackCheckTest(unittest.TestCase):
    """Each test writes a hand-back, a task file, and a session file, and runs the checker."""

    # Run the checker. Return the exit code and all output.
    def check(self, text: str, questions: str = "None.", session: str | None = None, *options: str) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "handback.md").write_text(text, encoding="utf-8")
            (root / "task.md").write_text(TASK.format(questions=questions), encoding="utf-8")
            command = [sys.executable, "-I", str(SCRIPT), str(root / "handback.md"), "--task", str(root / "task.md"), *options]
            if session is not None:
                (root / "session.jsonl").write_text(session, encoding="utf-8")
                command += ["--session", str(root / "session.jsonl")]
            result = subprocess.run(command, capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_question_with_a_task_quote_passes(self) -> None:
        text = handback("Question", gap='"Save the task with its title." gives no result for an empty title.', question="What do I return?")
        code, output = self.check(text)
        self.assertEqual(code, 0, output)

    def test_question_without_a_task_quote_fails(self) -> None:
        for gap in ("The task is not clear.", '"Save the record" is missing.', '"Errors" is empty.'):
            code, output = self.check(handback("Question", gap=gap, question="What do I return?"))
            self.assertEqual(code, 1, gap)
            self.assertIn("Gap: quote 3 or more words", output)

    def test_third_question_fails(self) -> None:
        text = handback("Question", gap='"Save the task with its title." is not clear.', question="Which table?")
        self.assertEqual(self.check(text, ENTRY.format(n=1))[0], 0)
        code, output = self.check(text, ENTRY.format(n=1) + "\n" + ENTRY.format(n=2))
        self.assertEqual(code, 1)
        self.assertIn("Raise the tier", output)

    def test_question_cap_counts_only_the_questions_section(self) -> None:
        text = handback("Question", gap='"Save the task with its title." is not clear.', question="Which table?")
        task = TASK.format(questions="None.").replace("## Questions\n\nNone.\n", "") + ENTRY.format(n=1) + ENTRY.format(n=2)
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "h.md").write_text(text, encoding="utf-8")
            (Path(folder) / "t.md").write_text(task, encoding="utf-8")
            result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(Path(folder) / "h.md"), "--task", str(Path(folder) / "t.md")],
                                    capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_free_text_claim_fails(self) -> None:
        text = handback("Escalated", gap='"Save the task with its title."', claim="Too complex for me")
        code, output = self.check(text, session=claude_session(["ls"] * 6))
        self.assertEqual(code, 1)
        self.assertIn("A free-text reason is not a claim", output)

    def test_tier_rule_claim_needs_effort(self) -> None:
        text = handback("Escalated", gap='"Save the task with its title."', claim="Tier rule, row 4")
        code, output = self.check(text, session=claude_session(["ls", "cat src/save.py"]))
        self.assertEqual(code, 1)
        self.assertIn("2 tool calls", output)
        code, output = self.check(text, session=claude_session(["ls"] * 5))
        self.assertEqual(code, 0, output)
        self.assertIn("row 9 is not", self.check(text.replace("row 4", "row 9"), session=claude_session(["ls"] * 5))[1])

    def test_escalation_needs_a_session_file(self) -> None:
        code, output = self.check(handback("Escalated", gap='"Save the task with its title."', claim="Tier rule, row 4"))
        self.assertEqual(code, 1)
        self.assertIn("give --session", output)

    def test_test_fails_claim_needs_a_test_run_and_evidence(self) -> None:
        text = handback("Escalated", gap='"Save the task with its title."', claim="Test fails", evidence="pytest: 1 failed")
        code, output = self.check(text, session=claude_session(["ls"] * 6))
        self.assertEqual(code, 1)
        self.assertIn("ran no test command", output)
        code, output = self.check(text, session=codex_session(["ls"] * 5 + ["python3 -m pytest tests"]))
        self.assertEqual(code, 0, output)
        no_evidence = text.replace("pytest: 1 failed", "None")
        self.assertIn("Evidence: give", self.check(no_evidence, session=codex_session(["pytest"] * 6))[1])

    def test_unknown_result_fails(self) -> None:
        code, output = self.check(handback("Gave up"))
        self.assertEqual(code, 1)
        self.assertIn("Result: give one of", output)

    def test_done_of_weak_tier_finds_stubs(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-C", str(root)]
            subprocess.run(git[:-2] + ["init", "-q", str(root)], check=True)
            (root / "save.py").write_text("def save_task(title):\n    return 1\n", encoding="utf-8")
            subprocess.run(git + ["add", "."], check=True)
            subprocess.run(git + ["commit", "-q", "-m", "base"], check=True)
            base = subprocess.run(git + ["rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
            (root / "save.py").write_text("def save_task(title):\n    # TODO: check the title\n    todo_list = []\n    return NotImplemented\n", encoding="utf-8")
            (root / "notes.md").write_text("Remove each TODO marker.\n", encoding="utf-8")
            subprocess.run(git + ["add", "."], check=True)
            subprocess.run(git + ["commit", "-q", "-m", "work"], check=True)
            code, output = self.check(handback("Done"), "None.", None, "--base", base, "--root", str(root))
            self.assertEqual(code, 1)
            self.assertIn("TODO: check the title", output)
            self.assertNotIn("todo_list", output)
            self.assertNotIn("return NotImplemented", output)
            self.assertNotIn("notes.md", output)
            (root / "later.py").write_text("x = 1\n", encoding="utf-8")
            code, output = self.check(handback("Done"), "None.", None, "--base", base, "--root", str(root))
            self.assertIn("not committed", output)
            code, output = self.check(handback("Done"))
            self.assertEqual(code, 1)
            self.assertIn("give --base", output)

    def test_done_checks_protected_tests_and_the_acceptance_table(self) -> None:
        task = TASK.format(questions="None.").replace("**Tier:** t0.", "**Covers:** DEMO-001-R01\n**Tier:** t2.").replace(
            "## Questions", "## Controls\n\n**Input:** `title` is 1 to 200 characters.\n\n"
            "## Acceptance tests\n\n**Test file:** `tests/test_save.py`\n\n1. `test_saves_title`\n\n## Questions")
        table = ("**Acceptance:**\n\n| Item | Test | Result |\n| --- | --- | --- |\n| test_saves_title | test_saves_title | PASS |\n"
                 "| DEMO-001-R01 | test_saves_title | PASS |\n| Controls: Input | test_saves_title | PASS |\n")
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-C", str(root)]
            subprocess.run(git[:-2] + ["init", "-q", str(root)], check=True)
            (root / "tests").mkdir()
            (root / "tests" / "test_save.py").write_text("def test_saves_title():\n    assert save_task('A') == 1\n", encoding="utf-8")
            subprocess.run(git + ["add", "."], check=True)
            subprocess.run(git + ["commit", "-q", "-m", "task and tests"], check=True)
            base = subprocess.run(git + ["rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
            (root / "task.md").write_text(task, encoding="utf-8")
            (root / "src").mkdir()
            (root / "src" / "save.py").write_text("def save_task(title):\n    return 1\n", encoding="utf-8")
            (root / "README.md").write_text("Save a task with its title.\n", encoding="utf-8")
            subprocess.run(git + ["add", "src/save.py", "README.md"], check=True)
            subprocess.run(git + ["commit", "-q", "-m", "code"], check=True)
            command = [sys.executable, "-I", str(SCRIPT), str(root / "h.md"), "--task", str(root / "task.md"), "--base", base, "--root", str(root)]

            # A complete table passes, and the checker prints the size.
            (root / "h.md").write_text(handback("Done") + table, encoding="utf-8")
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("SIZE 2 code lines", result.stdout)

            # Tests can wait for the milestone. The hand-back must say they did not run.
            (root / "h.md").write_text(handback("Done") + table.replace("PASS", "NOT RUN"), encoding="utf-8")
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stdout)

            # A missing line in the table fails.
            (root / "h.md").write_text(handback("Done") + table.replace("| Controls: Input | test_saves_title | PASS |\n", ""), encoding="utf-8")
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 1)
            self.assertIn("Controls: Input", result.stdout)

            # A file that Changes does not name fails. A document is allowed.
            (root / "h.md").write_text(handback("Done") + table, encoding="utf-8")
            (root / "src" / "config.py").write_text("LIMIT = 200\n", encoding="utf-8")
            subprocess.run(git + ["add", "src/config.py"], check=True)
            subprocess.run(git + ["commit", "-q", "-m", "other file"], check=True)
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 1)
            self.assertIn("src/config.py: the task's Changes section does not name this file", result.stdout)
            self.assertNotIn("README.md", result.stdout)
            self.assertNotIn("src/save.py:", result.stdout)

            # A change to the protected test file, with a skip marker, fails.
            (root / "h.md").write_text(handback("Done") + table, encoding="utf-8")
            (root / "tests" / "test_save.py").write_text("import pytest\n@pytest.mark.skip\ndef test_saves_title():\n    pass\n", encoding="utf-8")
            subprocess.run(git + ["commit", "-q", "-am", "skip"], check=True)
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 1)
            self.assertIn("protected test file", result.stdout)
            self.assertIn("skip marker", result.stdout)
            self.assertIn("has no assertion", result.stdout)


if __name__ == "__main__":
    unittest.main()
