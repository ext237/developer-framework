"""Tests for the agent builder.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the agent builder still writes correct agent files.
The agent builder is framework/agents/build_agents.py. Setup runs the agent builder in a project
to write the developer, reviewer, qa, and security agent files for Claude Code and Codex.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_build_agents.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "framework" / "agents" / "build_agents.py"
SOURCE = ROOT / "framework" / "agents"
SKILLS = ROOT / "framework" / "skills"


# Run the builder into a temporary project root.
def run(root: Path, *extra: str, source: Path = SOURCE) -> subprocess.CompletedProcess:
    """Run build_agents.py with the framework sources and skills."""
    command = [sys.executable, "-I", str(SCRIPT), "--source", str(source), "--skills", str(SKILLS), "--root", str(root), *extra]
    return subprocess.run(command, capture_output=True, text=True, check=False)


# Copy the role sources and models.json into the temporary folder, so that a test can change models.json.
def copy_source(folder: Path) -> Path:
    source = folder / "sources"
    shutil.copytree(SOURCE, source, ignore=shutil.ignore_patterns("__pycache__"))
    return source



# Each test gets its own temporary project.
class BuildAgentsTests(unittest.TestCase):
    """Check both targets, the plan-only default, and the protection of hand-made files."""

    def test_plan_only_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            result = run(Path(folder))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((Path(folder) / ".claude").exists())

    def test_writes_both_targets(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            result = run(Path(folder), "--project-skills", "python", "--write")
            self.assertEqual(result.returncode, 0, result.stderr)
            reviewer = (Path(folder) / ".claude" / "agents" / "reviewer.md").read_text(encoding="utf-8")
            self.assertIn("tools: Read, Grep, Glob, Bash\n", reviewer)
            self.assertIn("  - python", reviewer)
            for path in (Path(folder) / ".codex" / "agents").glob("*.toml"):
                data = tomllib.loads(path.read_text(encoding="utf-8"))
                self.assertIn("developer_instructions", data)
            codex = tomllib.loads((Path(folder) / ".codex" / "agents" / "reviewer.toml").read_text(encoding="utf-8"))
            self.assertNotIn("sandbox_mode", codex)
            self.assertIn("Do not create, edit, or delete files.", codex["developer_instructions"])
            self.assertIn("Do not read the files of other skills.", codex["developer_instructions"])
            self.assertIn("Do not read the files of other skills.", reviewer)

    def test_models_file_sets_the_model_and_the_tier_copies(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            result = run(Path(folder), "--write")
            self.assertEqual(result.returncode, 0, result.stderr)
            agents = Path(folder) / ".claude" / "agents"
            self.assertIn("model: sonnet\n", (agents / "developer.md").read_text(encoding="utf-8"))
            copy = (agents / "developer-t1.md").read_text(encoding="utf-8")
            self.assertIn("name: developer-t1\n", copy)
            self.assertIn("model: haiku\n", copy)
            self.assertIn("Your model tier is t1.", copy)
            self.assertIn("model: opus\n", (agents / "security.md").read_text(encoding="utf-8"))
            security_t4 = (agents / "security-t4.md").read_text(encoding="utf-8")
            self.assertIn("model: opus\neffort: high\n", security_t4)
            self.assertIn("Your model tier is t4.", security_t4)
            self.assertTrue((agents / "developer-t4.md").is_file())
            codex = tomllib.loads((Path(folder) / ".codex" / "agents" / "developer-t1.toml").read_text(encoding="utf-8"))
            expected = json.loads((SOURCE / "models.json").read_text(encoding="utf-8"))["tiers"]["t1"].get("codex", "")
            self.assertEqual(codex.get("model", ""), expected)

    def test_code_agents_can_read_the_interface_skills(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            result = run(Path(folder), "--write")
            self.assertEqual(result.returncode, 0, result.stderr)
            agents = Path(folder) / ".claude" / "agents"
            for name in ("developer", "developer-t1", "reviewer"):
                text = (agents / f"{name}.md").read_text(encoding="utf-8")
                self.assertIn("**Skills:** line of the handoff", text, name)
                self.assertIn("`ui-notifications` skill", text, name)

    def test_only_weak_tiers_get_the_guided_steps(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            result = run(Path(folder), "--write")
            self.assertEqual(result.returncode, 0, result.stderr)
            agents = Path(folder) / ".claude" / "agents"
            self.assertIn("## Guided steps for `t0` and `t1`", (agents / "developer-t1.md").read_text(encoding="utf-8"))
            for name in ("developer", "developer-t3", "developer-t4", "reviewer"):
                self.assertNotIn("Guided steps", (agents / f"{name}.md").read_text(encoding="utf-8"), name)
            codex = tomllib.loads((Path(folder) / ".codex" / "agents" / "developer-t1.toml").read_text(encoding="utf-8"))
            self.assertIn("Run the acceptance tests that came with the task", codex["developer_instructions"])
            self.assertIn("hand back **Question**", (agents / "developer.md").read_text(encoding="utf-8"))

    def test_empty_model_inherits_and_codex_model_is_written(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            source = copy_source(Path(folder))
            models = json.loads((source / "models.json").read_text(encoding="utf-8"))
            models["tiers"]["t2"] = {"claude": "", "claude_effort": "medium", "codex": "my-codex-model", "codex_effort": "low"}
            (source / "models.json").write_text(json.dumps(models), encoding="utf-8")
            result = run(Path(folder), "--write", source=source)
            self.assertEqual(result.returncode, 0, result.stderr)
            claude = (Path(folder) / ".claude" / "agents" / "qa.md").read_text(encoding="utf-8")
            self.assertIn("model: inherit\neffort: medium\n", claude)
            codex = tomllib.loads((Path(folder) / ".codex" / "agents" / "qa.toml").read_text(encoding="utf-8"))
            self.assertEqual(codex["model"], "my-codex-model")
            self.assertEqual(codex["model_reasoning_effort"], "low")
            self.assertNotIn("effort:", (Path(folder) / ".claude" / "agents" / "developer-t3.md").read_text(encoding="utf-8"))

    def test_bad_tier_is_a_problem(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            source = copy_source(Path(folder))
            models = json.loads((source / "models.json").read_text(encoding="utf-8"))
            models["roles"]["developer"]["copies"] = ["t0"]
            (source / "models.json").write_text(json.dumps(models), encoding="utf-8")
            result = run(Path(folder), source=source)
            self.assertEqual(result.returncode, 1)
            self.assertIn("role developer: tier t0", result.stderr)

    def test_bad_runner_is_a_problem(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            source = copy_source(Path(folder))
            models = json.loads((source / "models.json").read_text(encoding="utf-8"))
            models["tiers"]["t2"]["runner"] = "command"
            (source / "models.json").write_text(json.dumps(models), encoding="utf-8")
            result = run(Path(folder), source=source)
            self.assertEqual(result.returncode, 1)
            self.assertIn("tier t2: runner command", result.stderr)

    def test_removed_copy_file_is_removed(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            source = copy_source(Path(folder))
            self.assertEqual(run(Path(folder), "--write", source=source).returncode, 0)
            models = json.loads((source / "models.json").read_text(encoding="utf-8"))
            models["roles"]["developer"]["copies"] = ["t3"]
            (source / "models.json").write_text(json.dumps(models), encoding="utf-8")
            mine = Path(folder) / ".claude" / "agents" / "my-agent.md"
            mine.write_text("My own agent.\n", encoding="utf-8")
            result = run(Path(folder), "--write", source=source)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("REMOVE", result.stdout)
            self.assertFalse((Path(folder) / ".claude" / "agents" / "developer-t1.md").exists())
            self.assertFalse((Path(folder) / ".codex" / "agents" / "developer-t1.toml").exists())
            self.assertTrue(mine.is_file())

    def test_does_not_overwrite_a_hand_made_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            mine = Path(folder) / ".claude" / "agents" / "qa.md"
            mine.parent.mkdir(parents=True)
            mine.write_text("My own QA agent.\n", encoding="utf-8")
            result = run(Path(folder), "--write")
            self.assertEqual(result.returncode, 1)
            self.assertEqual(mine.read_text(encoding="utf-8"), "My own QA agent.\n")

    def test_missing_skill_is_a_problem(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            result = run(Path(folder), "--project-skills", "nosuch")
            self.assertEqual(result.returncode, 1)
            self.assertIn("nosuch", result.stderr)

    def test_allow_missing_leaves_the_skill_out(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            result = run(Path(folder), "--project-skills", "nosuch", "--allow-missing", "--write")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("skill nosuch is not installed; left out", result.stdout)
            developer = (Path(folder) / ".claude" / "agents" / "developer.md").read_text(encoding="utf-8")
            self.assertNotIn("nosuch", developer)


if __name__ == "__main__":
    unittest.main()
