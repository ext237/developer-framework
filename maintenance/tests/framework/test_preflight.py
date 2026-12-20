"""Tests for the preflight script.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the preflight script still finds missing tools correctly.
The preflight script is framework/skills/preflight/scripts/preflight.py. Projects run the preflight script
before work starts, to find the tools that are not installed.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_preflight.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[3] / "framework" / "skills" / "preflight" / "scripts" / "preflight.py"


# Build a skills folder with one ready tool, one missing tool, and one manual tool.
def write_skills(root: Path, missing_level: str) -> Path:
    """Write a temporary skills folder and return its path."""
    skill = root / "skills" / "demo"
    skill.mkdir(parents=True)
    tools = {"tools": [
        {"name": "Python", "level": "required", "check": f'"{sys.executable}" --version'},
        {"name": "Missing", "level": missing_level, "check": "definitely-not-a-real-tool-4821 --version",
         "install": "brew install missing", "docs": "https://example.com/missing"},
        {"name": "Manual", "level": "manual", "check": None},
    ]}
    (skill / "tools.json").write_text(json.dumps(tools), encoding="utf-8")
    return root / "skills"


# Run the script and return the exit code and the JSON results by name.
def run(project: Path, skills: Path, *extra: str) -> tuple[int, dict[str, dict]]:
    """Run preflight.py with --json."""
    result = subprocess.run(
        [sys.executable, "-I", str(SCRIPT), str(project), "--skills", str(skills), "--json", *extra],
        capture_output=True, text=True, check=False,
    )
    rows = json.loads(result.stdout) if result.stdout.strip() else []
    return result.returncode, {row["name"]: row for row in rows}


# Each test gets its own temporary project and skills folder.
class PreflightTests(unittest.TestCase):
    """Check statuses, exit codes, and the workspace checks."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.project = self.root / "project"
        self.project.mkdir()

    def test_missing_required_tool_fails(self) -> None:
        code, rows = run(self.project, write_skills(self.root, "required"))
        self.assertEqual(code, 1)
        self.assertEqual(rows["Python"]["status"], "READY")
        self.assertEqual(rows["Missing"]["status"], "MISSING")
        self.assertEqual(rows["Missing"]["install"], "brew install missing")
        self.assertNotIn("Manual", rows)

    def test_missing_recommended_tool_passes(self) -> None:
        code, _ = run(self.project, write_skills(self.root, "recommended"))
        self.assertEqual(code, 0)

    def test_setup_mode_lists_install_for_ready_tools(self) -> None:
        code, rows = run(self.project, write_skills(self.root, "recommended"), "--setup")
        self.assertEqual(code, 0)
        self.assertEqual(rows["Manual"]["status"], "MANUAL")
        self.assertTrue(rows["Python"]["status"] == "READY")
        self.assertNotIn("names that differ only in case", rows)

    def test_project_claude_settings_warn_when_allow_rules_are_missing(self) -> None:
        skills = write_skills(self.root, "recommended")
        settings = self.project / ".claude"
        settings.mkdir()
        (settings / "settings.json").write_text('{"permissions": {"deny": ["Read(.env)"]}}', encoding="utf-8")
        code, rows = run(self.project, skills)
        self.assertEqual(code, 0)
        warning = rows["Claude Code permissions"]
        self.assertEqual(warning["status"], "WARN")
        self.assertIn("No allow rules found. Agents will stop at every prompt.", warning["detail"])
        (settings / "settings.local.json").write_text('{"permissions": {"allow": ["Bash(ls)"]}}', encoding="utf-8")
        code, rows = run(self.project, skills, "--setup")
        self.assertEqual(code, 0)
        self.assertNotIn("Claude Code permissions", rows)

    def test_permission_probe_covers_nested_swift_and_reports_denied_calls(self) -> None:
        settings = self.project / ".claude"
        settings.mkdir()
        (settings / "settings.local.json").write_text(json.dumps({"permissions": {
            "allow": ["Bash(swift test *)", "Write(/ClerkKit/Sources/**)"],
            "deny": ["Bash(git push *)", "Read(.env)"],
        }}), encoding="utf-8")
        command = "Bash(swift test --package-path ClerkKit --filter SomeTests)"
        source = "Write(/ClerkKit/Sources/X/File.swift)"
        wrong_path = "Write(/ClerkKit/SourceOther/File.swift)"
        code, rows = run(self.project, self.root / "unused", "--permission-probe", command,
                         "--permission-probe", source, "--permission-probe", wrong_path,
                         "--permission-probe", "Bash(git push)", "--permission-probe", "Read(.env)")
        self.assertEqual(code, 0)
        self.assertEqual(rows[command]["status"], "READY")
        self.assertEqual(rows[source]["status"], "READY")
        self.assertIn("No matching", rows[wrong_path]["detail"])
        self.assertEqual(rows["Bash(git push)"]["detail"], "Matching deny rule")
        self.assertEqual(rows["Read(.env)"]["detail"], "Matching deny rule")

    def test_required_path_and_bad_names(self) -> None:
        (self.project / "CON.txt").write_text("x", encoding="utf-8")
        code, rows = run(self.project, write_skills(self.root, "recommended"), "--require-path", "docs/README.md")
        self.assertEqual(code, 1)
        self.assertEqual(rows["path docs/README.md"]["status"], "FAIL")
        self.assertEqual(rows["names that Windows rejects"]["status"], "WARN")

    def test_other_system_tool_does_not_fail(self) -> None:
        skills = write_skills(self.root, "recommended")
        other = "windows" if sys.platform != "win32" else "macos"
        tools = {"tools": [{"name": "Elsewhere", "level": "required", "platforms": [other], "check": "nothing-4821"}]}
        (skills / "demo" / "tools.json").write_text(json.dumps(tools), encoding="utf-8")
        code, rows = run(self.project, skills)
        self.assertEqual(code, 0)
        self.assertEqual(rows["Elsewhere"]["status"], "OTHER SYSTEM")

    def test_project_tools_and_check_for_each_system(self) -> None:
        skills = write_skills(self.root, "recommended")
        (self.project / ".agents").mkdir()
        check = {"macos": f'"{sys.executable}" --version', "linux": f'"{sys.executable}" --version',
                 "windows": f'"{sys.executable}" --version'}
        tools = {"tools": [{"name": "Project tool", "level": "required", "check": check}]}
        (self.project / ".agents" / "tools.json").write_text(json.dumps(tools), encoding="utf-8")
        code, rows = run(self.project, skills)
        self.assertEqual(code, 0)
        self.assertEqual(rows["Project tool"]["status"], "READY")
        self.assertEqual(rows["Project tool"]["skill"], "project")

    def test_no_tools_json_is_an_argument_error(self) -> None:
        empty = self.root / "empty"
        empty.mkdir()
        code, _ = run(self.project, empty)
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
