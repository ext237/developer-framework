"""Tests for the framework use checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the checker finds project files in the framework folders and project files that name a
framework path, and does not report the framework files or the tool settings. The checker is
framework/skills/code-review/scripts/check_framework_use.py.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_framework_use.py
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

SCRIPT = Path(__file__).resolve().parents[3] / "framework" / "skills" / "code-review" / "scripts" / "check_framework_use.py"


# A missing tool fails the test. The message names the tool and its install command, so that the owner can decide.
def require(test: unittest.TestCase, ready: object, tool: str, install: str) -> None:
    """Fail with MISSING DEPENDENCY when the tool is not ready."""
    if not ready:
        test.fail(f"MISSING DEPENDENCY: {tool}. The test did not run. Ask the owner to approve the install: {install}")
INSTALLED = (
    ".agents/skills/ui-components/SKILL.md",
    ".agents/skills/ui-components/assets/notice/notice.css",
    ".agents/agents/developer/AGENT.md",
    ".claude/hooks/hooks.py",
)


class FrameworkUseTest(unittest.TestCase):
    """Each test makes a small project with an install record, then runs the checker on it."""

    def setUp(self) -> None:
        self.project = Path(os.path.realpath(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, self.project, True)
        for path in INSTALLED:
            self.write(path, "framework file\n")
        self.write(".claude/agents/developer.md", "built\n")
        self.write(".claude/agents/developer-t1.md", "built\n")
        self.write(".agents/agents/models.json", json.dumps({"tiers": {"t1": {}, "t2": {}}}))
        record = {"answers": {"runtimes": ["claude"]}, "installed": {"files": {path: "x" for path in INSTALLED + (".agents/agents/models.json",)}}}
        self.write(".agents/setup.json", json.dumps(record))
        self.write("web/notice.css", "/* Copied from the ui-components skill. */\n.notice { color: red; }\n")

    # Write one file in the project.
    def write(self, path: str, text: str) -> None:
        target = self.project / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    # Run the checker on the project. Return the exit code and the output.
    def check(self) -> tuple[int, str]:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--root", str(self.project)],
                                capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_clean_project_passes(self) -> None:
        self.write(".github/workflows/checks.yml", "- run: python3 -I .agents/skills/code-review/scripts/check_diff.py\n")
        self.write("AGENTS.md", "Skills folders: `.agents/skills/`.\n")
        self.write(".claude/hooks/state/usage.jsonl", "{}\n")
        code, output = self.check()
        self.assertEqual(code, 0, output)
        self.assertIn("0 files in framework folders; 0 references", output)

    def test_project_file_in_a_framework_folder(self) -> None:
        self.write(".agents/skills/ui-components/assets/notice/my-page.js", "export const page = 1;\n")
        self.write(".claude/agents/invoice-helper.md", "an agent that setup did not build\n")
        code, output = self.check()
        self.assertEqual(code, 1, output)
        self.assertIn("FAIL FU01 .agents/skills/ui-components/assets/notice/my-page.js", output)
        self.assertIn("FAIL FU01 .claude/agents/invoice-helper.md", output)
        self.assertNotIn("developer-t1.md", output)

    def test_agent_folders_hold_only_built_agent_files(self) -> None:
        for path in (".claude/agents/developer.js", ".codex/agents/developer-t9.toml", ".claude/agents/sub/developer.md",
                     ".codex/agents/developer.md"):
            self.write(path, "x\n")
        self.write(".codex/agents/developer-t2.toml", "built\n")
        code, output = self.check()
        for path in (".claude/agents/developer.js", ".codex/agents/developer-t9.toml", ".claude/agents/sub/developer.md",
                     ".codex/agents/developer.md"):
            self.assertIn(f"FAIL FU01 {path}", output, path)
        self.assertNotIn("developer-t2.toml", output)

    def test_package_folders_are_not_read(self) -> None:
        require(self, shutil.which("git"), "git", "brew install git")
        subprocess.run(["git", "init", "-q"], cwd=self.project, check=True)
        self.write("vendor/lib/readme.txt", "See .agents/skills/x.\n")
        code, output = self.check()
        self.assertEqual(code, 0, output)

    def test_project_file_that_names_a_framework_path(self) -> None:
        self.write("web/app.js", "import { notice } from '../.agents/skills/ui-components/assets/notice/notice.js';\n")
        self.write("docs/project/patterns.md", "# Patterns\n\nSource: `.claude/skills/ui-components/`\n")
        code, output = self.check()
        self.assertEqual(code, 1, output)
        self.assertIn("FAIL FU02 web/app.js:1", output)
        self.assertIn("FAIL FU02 docs/project/patterns.md:3", output)

    def test_project_ignore_patterns(self) -> None:
        self.write("tools/install-notes.txt", "See .agents/skills/preflight/.\n")
        self.write(".agents/check-diff.json", '{"ignore": ["tools/**"]}')
        code, output = self.check()
        self.assertEqual(code, 0, output)

    def test_git_ignored_files_are_not_read(self) -> None:
        require(self, shutil.which("git"), "git", "brew install git")
        subprocess.run(["git", "init", "-q"], cwd=self.project, check=True)
        self.write(".gitignore", "build/\n")
        self.write("build/out.js", "// from .agents/skills/x\n")
        code, output = self.check()
        self.assertEqual(code, 0, output)

    def test_no_install_record_is_exit_2(self) -> None:
        (self.project / ".agents" / "setup.json").unlink()
        code, output = self.check()
        self.assertEqual(code, 2, output)
        self.assertIn("no install record", output)


if __name__ == "__main__":
    unittest.main()
