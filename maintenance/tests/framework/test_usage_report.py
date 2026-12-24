"""Tests for the usage report.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the usage report still reads the usage log of the Claude Code hooks correctly.
The usage report is framework/skills/team-workflow/scripts/usage_report.py. The hooks.py usage-log hook
writes the log. The coordinator and the owner run the report to audit the token use of each agent run.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_usage_report.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "framework" / "skills" / "team-workflow" / "scripts" / "usage_report.py"
MODELS = ROOT / "framework" / "agents" / "models.json"


# Return one log line.
def record(time: str, agent: str, agent_id: str, tier: str, task: str, model: str, output: int) -> dict:
    usage = {"requests": 1, "input": 10, "cache_write": 100, "cache_read": 1000, "output": output}
    return {"time": time, "session": "s1", "agent_id": agent_id, "agent": agent, "tier": tier, "task": task, "models": {model: usage}}


# Each test gets its own temporary project with a log, models.json, and one task file.
class UsageReportTests(unittest.TestCase):
    """Check the last-line rule, the groups, the flags, and a missing log."""

    def setUp(self) -> None:
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)
        (self.root / ".agents" / "agents").mkdir(parents=True)
        (self.root / ".agents" / "agents" / "models.json").write_text(MODELS.read_text(encoding="utf-8"), encoding="utf-8")
        tasks = self.root / "docs" / "milestones" / "milestone-1" / "JAMES-004-history" / "tasks"
        tasks.mkdir(parents=True)
        (tasks / "JAMES-004-T02-record.md").write_text("# JAMES-004-T02: Record\n\n**Tier:** t1. Two files.\n", encoding="utf-8")
        lines = [
            record("2026-12-01T10:00:00Z", "developer-t3", "a1", "t3", "JAMES-004-T02", "claude-opus-5-5", 50),
            record("2026-12-01T10:05:00Z", "developer-t3", "a1", "t3", "JAMES-004-T02", "claude-opus-5-5", 70),
            record("2026-12-02T09:00:00Z", "main", "", "", "", "claude-opus-5-5", 30),
            record("2026-12-03T09:00:00Z", "developer-t4", "a2", "t4", "", "claude-opus-5-5", 5),
        ]
        lines[2]["session"] = "s2"
        log = self.root / ".claude" / "hooks" / "state" / "usage.jsonl"
        log.parent.mkdir(parents=True)
        log.write_text("\n".join(json.dumps(line) for line in lines) + "\nnot json\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.folder.cleanup()

    def run_report(self, *extra: str) -> subprocess.CompletedProcess:
        """The tests never read the real Codex or Claude Code folders in the home folder."""
        codex = ["--codex-sessions", str(self.root / "codex"), "--claude-sessions", str(self.root / "claude")]
        return subprocess.run([sys.executable, "-I", str(SCRIPT), "--root", str(self.root), *codex, *extra],
                              capture_output=True, text=True, check=False)

    # Write one Codex session file, in the format of Codex CLI 0.174.
    def write_codex(self, name: str, cwd: Path, role: str | None, model: str, prompt: str, url: str = "") -> None:
        folder = self.root / "codex" / "2026" / "12" / "04"
        folder.mkdir(parents=True, exist_ok=True)
        total = {"input_tokens": 1000, "cached_input_tokens": 600, "cache_write_input_tokens": 0, "output_tokens": 9}
        lines = [
            {"type": "session_meta", "payload": {"id": name, "cwd": str(cwd), "timestamp": "2026-12-04T10:00:00Z", "agent_role": role,
                                                 "git": {"repository_url": url} if url else None}},
            {"type": "session_meta", "payload": {"id": "parent", "cwd": str(cwd), "agent_role": None}},
            {"type": "turn_context", "payload": {"model": model, "effort": "low"}},
            {"type": "response_item", "payload": {"type": "message", "role": "user", "content": [{"type": "input_text", "text": prompt}]}},
            {"type": "event_msg", "payload": {"type": "token_count", "info": {"total_token_usage": total}}},
        ]
        (folder / f"rollout-{name}.jsonl").write_text("\n".join(json.dumps(line) for line in lines) + "\n", encoding="utf-8")

    def test_reads_codex_sessions_of_the_project_only(self) -> None:
        self.write_codex("c1", self.root / "src", "developer-t1", "gpt-6-luna", "Task: JAMES-004-T02. Add the stub.")
        self.write_codex("c2", Path("/elsewhere"), None, "gpt-6.2-sol", "Other project.")
        result = self.run_report("--json", "--since", "2026-12-04")
        self.assertEqual(result.returncode, 0, result.stderr)
        runs = json.loads(result.stdout)
        self.assertEqual(len(runs), 1)
        run = runs[0]
        self.assertEqual((run["runtime"], run["agent"], run["tier"], run["task"]), ("codex", "developer-t1", "t1", "JAMES-004-T02"))
        self.assertEqual(run["start"], "2026-12-04T10:00:00Z")
        self.assertEqual(run["models"]["gpt-6-luna"]["input"], 400)
        self.assertEqual(run["models"]["gpt-6-luna"]["cache_read"], 600)
        self.assertEqual(run["flags"], [])

    def test_last_line_of_each_run_wins(self) -> None:
        result = self.run_report("--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        runs = json.loads(result.stdout)
        self.assertEqual(len(runs), 3)
        first = next(run for run in runs if run["agent_id"] == "a1")
        self.assertEqual(first["total"]["output"], 70)

    def test_flags_each_costly_run(self) -> None:
        result = self.run_report()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("3 runs; 3 flagged", result.stdout)
        self.assertIn("tier t3 is above the task tier t1", result.stdout)
        self.assertIn("main session on a t3 model", result.stdout)
        self.assertIn("t4 run with no task ID", result.stdout)

    def test_groups_by_task_and_since(self) -> None:
        result = self.run_report("--by", "task", "--since", "2026-12-02")
        self.assertIn("2 runs", result.stdout)
        self.assertIn("| (none) | 2 |", result.stdout)
        self.assertNotIn("JAMES-004-T02 |", result.stdout)

    def test_codex_run_in_a_worktree_matches_by_repository_url(self) -> None:
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(["git", "remote", "add", "origin", "https://example.com/team/app.git"], cwd=self.root, check=True)
        self.write_codex("w1", Path("/elsewhere/app-t02"), "developer", "gpt-6.2-sol", "Task: JAMES-004-T02.", "https://example.com/team/app")
        self.write_codex("w2", Path("/elsewhere/other"), None, "gpt-6.2-sol", "Other.", "https://example.com/team/other.git")
        runs = json.loads(self.run_report("--json", "--since", "2026-12-04").stdout)
        self.assertEqual([run["session"] for run in runs], ["w1"])

    # Write one Claude Code session file of a worktree, in the format of Claude Code 2.4.
    def write_claude(self, worktree: Path, session: str, prompt: str) -> None:
        folder = self.root / "claude" / re.sub(r"[^A-Za-z0-9]", "-", str(worktree.resolve()))
        folder.mkdir(parents=True, exist_ok=True)
        usage = {"input_tokens": 5, "cache_creation_input_tokens": 50, "cache_read_input_tokens": 500, "output_tokens": 8}
        lines = [
            {"type": "user", "timestamp": "2026-12-05T10:00:00Z", "message": {"role": "user", "content": prompt}},
            {"type": "assistant", "message": {"id": "m1", "model": "qwen3-coder", "usage": usage}},
            {"type": "assistant", "timestamp": "2026-12-05T10:02:00Z", "message": {"id": "m1", "model": "qwen3-coder", "usage": usage}},
        ]
        (folder / f"{session}.jsonl").write_text("\n".join(json.dumps(line) for line in lines) + "\n", encoding="utf-8")

    def test_reads_worktree_sessions_that_the_log_does_not_have(self) -> None:
        git = ["git", "-c", "user.name=Test", "-c", "user.email=test@example.com"]
        subprocess.run([*git, "init", "-q"], cwd=self.root, check=True)
        subprocess.run([*git, "commit", "-q", "--allow-empty", "-m", "start"], cwd=self.root, check=True)
        worktree = Path(self.folder.name + "-t02")
        self.addCleanup(subprocess.run, ["rm", "-rf", str(worktree)], check=False)
        subprocess.run([*git, "worktree", "add", "-q", str(worktree)], cwd=self.root, check=True)
        self.write_claude(worktree, "t0-run", "Task: JAMES-004-T02. Add the stub.")
        self.write_claude(worktree, "s1", "Task: JAMES-004-T02. The log has this session.")
        self.write_claude(self.root, "main-run", "The main folder has the hooks.")
        runs = json.loads(self.run_report("--json", "--since", "2026-12-05").stdout)
        self.assertEqual([run["session"] for run in runs], ["t0-run"])
        run = runs[0]
        self.assertEqual((run["runtime"], run["agent"], run["tier"], run["task"]), ("claude", "worktree", "t1", "JAMES-004-T02"))
        self.assertEqual(run["models"]["qwen3-coder"]["requests"], 1)
        self.assertEqual(run["models"]["qwen3-coder"]["cache_read"], 500)
        self.assertEqual((run["start"], run["duration_ms"]), ("2026-12-05T10:00:00Z", 120000))

    def test_export_merges_runs_into_one_csv(self) -> None:
        sheet = self.root / "agent-logs" / "activity.csv"
        result = self.run_report("--export", str(sheet))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("3 rows, 3 new", result.stderr)
        with sheet.open(newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        first = next(row for row in rows if row["agent_id"] == "a1")
        self.assertEqual((first["feature"], first["task"], first["output"], first["total"]), ("JAMES-004", "JAMES-004-T02", "70", "1180"))
        self.assertIn("above the task tier", first["flags"])
        self.assertEqual((first["start"], first["duration_ms"]), ("2026-12-01T10:05:00Z", ""))  # An old log line has no duration.
        self.write_codex("c1", self.root, "developer-t1", "gpt-6-luna", "Task: JAMES-004-T03.")
        result = self.run_report("--export", str(sheet))
        self.assertIn("4 rows, 1 new", result.stderr)

    def test_export_changes_an_old_time_column_to_start(self) -> None:
        sheet = self.root / "agent-logs" / "activity.csv"
        sheet.parent.mkdir(parents=True)
        with sheet.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=("time", "runtime", "session", "agent_id", "model", "result"))
            writer.writeheader()
            writer.writerow({"time": "2026-11-30T08:00:00Z", "runtime": "codex", "session": "old", "agent_id": "", "model": "m", "result": "Done"})
        self.assertEqual(self.run_report("--export", str(sheet)).returncode, 0)
        with sheet.open(newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)
        self.assertEqual(reader.fieldnames[:2], ["start", "duration_ms"])
        self.assertNotIn("time", reader.fieldnames)
        old = next(row for row in rows if row["session"] == "old")
        self.assertEqual((old["start"], old["duration_ms"], old["result"]), ("2026-11-30T08:00:00Z", "", "Done"))

    def test_export_takes_the_result_from_the_hand_back(self) -> None:
        sheet = self.root / "agent-logs" / "activity.csv"
        runs = self.root / ".agents" / "runs" / "JAMES-004-T02"
        runs.mkdir(parents=True)
        (runs / "hand-back-developer.md").write_text("**Agent:** developer\n**Result:** Escalated\n", encoding="utf-8")
        self.run_report("--export", str(sheet))
        (runs / "hand-back-developer.md").write_text("**Agent:** developer\n**Result:** Done\n", encoding="utf-8")
        self.run_report("--export", str(sheet))
        with sheet.open(newline="", encoding="utf-8") as file:
            row = next(row for row in csv.DictReader(file) if row["agent_id"] == "a1")
        self.assertEqual(row["result"], "Escalated")

    # Write an activity file with one developer row for each (time, tier, model, task, result).
    def write_activity(self, rows: list[tuple[str, str, str, str, str]]) -> Path:
        path = self.root / "agent-logs" / "activity.csv"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=("time", "task", "agent", "tier", "model", "result"))
            writer.writeheader()
            for time, tier, model, task, result in rows:
                writer.writerow({"time": time, "task": task, "agent": f"developer-{tier}", "tier": tier, "model": model, "result": result})
        return path

    def test_probation_ends_after_three_clean_tasks(self) -> None:
        self.write_activity([
            ("2026-12-01", "t1", "luna", "JAMES-004-T01", "Done"),
            ("2026-12-02", "t1", "luna", "JAMES-004-T02", "Done"),
            ("2026-12-03", "t0", "qwen", "JAMES-004-T03", "Escalated"),
            ("2026-12-04", "t1", "luna", "JAMES-004-T04", "Done"),
        ])
        output = self.run_report("--probation").stdout
        self.assertIn("t1  luna  trusted", output)
        self.assertIn("t0  qwen  ON PROBATION: 0/3 clean tasks", output)

    def test_failed_task_starts_the_count_again_and_new_model_starts_at_zero(self) -> None:
        self.write_activity([
            ("2026-12-01", "t1", "luna", "JAMES-004-T01", "Done"),
            ("2026-12-02", "t1", "luna", "JAMES-004-T02", "Done"),
            ("2026-12-03", "t1", "luna", "JAMES-004-T03", "Done"),
        ])
        findings = self.root / ".agents" / "runs" / "JAMES-004-T02"
        findings.mkdir(parents=True)
        (findings / "findings.md").write_text("| ID | Area | Severity |\n| F1 | Correctness | Major | x |\n", encoding="utf-8")
        output = self.run_report("--probation").stdout
        self.assertIn("ON PROBATION: 1/3 clean tasks. Last failed task: JAMES-004-T02", output)
        self.write_activity([
            ("2026-12-01", "t1", "luna", "JAMES-004-T01", "Done"),
            ("2026-12-05", "t1", "luna-2", "JAMES-004-T05", "Done"),
        ])
        self.assertIn("t1  luna-2  ON PROBATION: 1/3", self.run_report("--probation").stdout)

    def test_rejected_claim_in_the_work_log_fails_the_task(self) -> None:
        self.write_activity([("2026-12-01", "t1", "luna", "JAMES-004-T02", "Done")])
        task = self.root / "docs" / "milestones" / "milestone-1" / "JAMES-004-history" / "tasks" / "JAMES-004-T02-record.md"
        task.write_text(task.read_text(encoding="utf-8") + "\n## Work log\n\nRejected Escalated (t0): the fact is in Errors.\n", encoding="utf-8")
        self.assertNotIn("Last failed task", self.run_report("--probation").stdout)
        task.write_text(task.read_text(encoding="utf-8") + "Rejected Question (t1): the task gives the table.\n", encoding="utf-8")
        self.assertIn("Last failed task: JAMES-004-T02", self.run_report("--probation").stdout)

    def test_split_in_the_work_log_fails_the_task_for_that_tier_only(self) -> None:
        self.write_activity([("2026-12-01", "t1", "luna", "JAMES-004-T02", "Done")])
        task = self.root / "docs" / "milestones" / "milestone-1" / "JAMES-004-history" / "tasks" / "JAMES-004-T02-record.md"
        task.write_text(task.read_text(encoding="utf-8") + "\n## Work log\n\nSplit into 2 parts (t0): test_saves_change.\n", encoding="utf-8")
        self.assertNotIn("Last failed task", self.run_report("--probation").stdout)
        task.write_text(task.read_text(encoding="utf-8") + "Split into 3 parts (t1): test_lists_changes.\n", encoding="utf-8")
        self.assertIn("Last failed task: JAMES-004-T02", self.run_report("--probation").stdout)

    def test_failure_after_trust_starts_the_probation_again(self) -> None:
        self.write_activity([
            ("2026-12-01", "t1", "luna", "JAMES-004-T01", "Done"),
            ("2026-12-02", "t1", "luna", "JAMES-004-T02", "Done"),
            ("2026-12-03", "t1", "luna", "JAMES-004-T03", "Done"),
            ("2026-12-04", "t1", "luna", "JAMES-004-T04", "Done"),
        ])
        findings = self.root / ".agents" / "runs" / "JAMES-004-T04"
        findings.mkdir(parents=True)
        (findings / "findings.md").write_text("| ID | Area | Severity |\n| F1 | Security | Blocking | x |\n", encoding="utf-8")
        self.assertIn("t1  luna  ON PROBATION: 0/3 clean tasks. Last failed task: JAMES-004-T04", self.run_report("--probation").stdout)

    def test_probation_without_activity_file_exits_2(self) -> None:
        result = self.run_report("--probation")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Run --export first", result.stderr)

    def test_missing_log_exits_2(self) -> None:
        result = self.run_report("--log", str(self.root / "none.jsonl"))
        self.assertEqual(result.returncode, 2)
        self.assertIn("no usage log", result.stderr)


if __name__ == "__main__":
    unittest.main()
