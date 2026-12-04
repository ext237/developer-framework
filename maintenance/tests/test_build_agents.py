"""Tests for the agent builder.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the agent builder still writes correct agent files.
The agent builder is framework/agents/build_agents.py. Setup runs the agent builder in a project
to write the developer, reviewer, qa, and security agent files for Claude Code and Codex.

How to run this test file:
    Run this test file before each merge of the developer-framework repository.

    Run this test file only:  python3 -I maintenance/tests/test_build_agents.py
    Run all maintenance tests:  python3 -B -m unittest discover -s maintenance/tests
"""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "framework" / "agents" / "build_agents.py"
SOURCE = ROOT / "framework" / "agents"
SKILLS = ROOT / "framework" / "skills"


# Run the builder into a temporary project root.
def run(root: Path, *extra: str) -> subprocess.CompletedProcess:
    """Run build_agents.py with the framework sources and skills."""
    command = [sys.executable, "-I", str(SCRIPT), "--source", str(SOURCE), "--skills", str(SKILLS), "--root", str(root), *extra]
    return subprocess.run(command, capture_output=True, text=True, check=False)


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
