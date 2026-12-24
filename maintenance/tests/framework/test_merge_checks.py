"""Tests for the merge checks and the pre-push hook.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

The script is framework/skills/definition-of-done/scripts/merge_checks.py. The hook is the skill's
assets/pre-push-template.sh. Each test makes a temporary Git project with a few installed skills,
and a branch with one change. A fake gitleaks program stands in for the real one, so that the tests
do not need Gitleaks.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_merge_checks.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import json
import os
import runpy
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
SKILLS = ROOT / "framework" / "skills"
SKILL = SKILLS / "definition-of-done"
INSTALLED = ("definition-of-done", "code-review", "asd-ste100", "security-review")
GIT = ["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false",
       "-c", "core.hooksPath=/dev/null"]


class PythonTestRoutingTest(unittest.TestCase):
    def test_python_limits_apply_only_to_python_test_files(self) -> None:
        check = runpy.run_path(str(SKILL / "scripts" / "merge_checks.py"))["is_python_test"]
        self.assertTrue(check("Test tests/unit/test_one.py"))
        self.assertFalse(check("Test tests/e2e/page.spec.ts"))
        self.assertFalse(check("Writing"))


# A missing tool fails the test. The message names the tool and its install command, so that the owner can decide.
def require(test: unittest.TestCase, ready: object, tool: str, install: str) -> None:
    """Fail with MISSING DEPENDENCY when the tool is not ready."""
    if not ready:
        test.fail(f"MISSING DEPENDENCY: {tool}. The test did not run. Ask the owner to approve the install: {install}")


class MergeChecksTest(unittest.TestCase):
    """Each test runs the merge checks on a temporary Git project."""

    def setUp(self) -> None:
        require(self, shutil.which("git"), "git", "brew install git")
        self.project = Path(os.path.realpath(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, self.project, True)
        for name in INSTALLED:
            shutil.copytree(SKILLS / name, self.project / ".agents" / "skills" / name,
                            ignore=shutil.ignore_patterns("__pycache__"))
        (self.project / "README.md").write_text("# Demo\n\nThe demo project.\n", encoding="utf-8")
        (self.project / ".gitignore").write_text(".agents/warnings.md\n", encoding="utf-8")  # Setup adds this line.
        self.git("init", "-q", "-b", "main")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "Base")
        self.git("switch", "-q", "-c", "change")
        # The bin folder has git, python3, and a fake gitleaks that passes. Remove the fake to test a missing tool.
        self.bin = self.project.parent / f"{self.project.name}-bin"
        self.bin.mkdir()
        self.addCleanup(shutil.rmtree, self.bin, True)
        (self.bin / "git").symlink_to(shutil.which("git"))
        (self.bin / "python3").symlink_to(sys.executable)
        fake = self.bin / "gitleaks"
        fake.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        fake.chmod(0o755)

    def git(self, *args: str) -> None:
        subprocess.run([*GIT, *args], cwd=self.project, check=True, capture_output=True)

    def commit(self, name: str, text: str) -> None:
        path = self.project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", f"Change {name}")

    # Run the merge checks script, as the pre-push hook does, or with --base main.
    def run_checks(self, *args: str, stdin: str = "") -> tuple[int, str]:
        env = {**os.environ, "PATH": str(self.bin)}
        script = self.project / ".agents" / "skills" / "definition-of-done" / "scripts" / "merge_checks.py"
        result = subprocess.run([sys.executable, "-I", str(script), *args], cwd=self.project, input=stdin,
                                capture_output=True, text=True, env=env, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_good_change_passes(self) -> None:
        self.commit("docs/guide.md", "# Guide\n\nRun the check before each merge.\n")
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 0, output)
        self.assertIn("MERGE CHECKS PASS", output)
        self.assertRegex(output, r"PASS +[0-9.]+s +Writing")

    def test_failed_check_blocks_and_names_the_check(self) -> None:
        long = " ".join(["word"] * 40) + ".\n"
        self.commit("docs/guide.md", "# Guide\n\n" + long)
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 1, output)
        self.assertIn("MERGE CHECKS BLOCKED: 1 check(s) failed: Writing.", output)

    def test_document_check_selects_the_profile_for_each_file(self) -> None:
        shutil.copytree(SKILLS / "docs-repository", self.project / ".agents" / "skills" / "docs-repository",
                        ignore=shutil.ignore_patterns("__pycache__"))
        (self.project / "LICENSE").write_text("MIT\n", encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "Add the document skill")
        self.git("branch", "-f", "main", "HEAD")  # The installed skill is part of the base, not of the change.
        # 29 words: more than the controlled limits, and less than the agent limit.
        long = ("Run the check on each file in the folder and then record the result in the log and then send "
                "the log to the owner for a review today.\n")
        self.commit(".agents/runs/DEMO-001-T01/hand-back-developer.md", "# Hand-back\n\n" + long)
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 0, output)
        self.assertRegex(output, r"PASS +[0-9.]+s +Documents")
        self.assertNotRegex(output, r"[0-9.]+s +Writing")
        self.commit("docs/guide.md", "# Guide\n\n" + long)
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 1, output)
        self.assertIn("MERGE CHECKS BLOCKED: 1 check(s) failed: Documents.", output)

    def test_fix_applies_the_safe_lint_fixes_before_the_checks_and_never_in_a_push(self) -> None:
        # A hook check with a fix command: the fix changes BAD to GOOD, and the check fails on BAD.
        skill = self.project / ".agents" / "skills" / "demo" / "SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("---\nname: demo\n---\n", encoding="utf-8")
        fix = ("import pathlib, sys\nfor name in sys.argv[1:]:\n    path = pathlib.Path(name)\n"
               "    path.write_text(path.read_text().replace('BAD', 'GOOD'))")
        check = "import pathlib, sys\nsys.exit(1 if any('BAD' in pathlib.Path(name).read_text() for name in sys.argv[1:]) else 0)"
        rules = {"checks": [{"name": "Demo lint", "skill": "demo", "files": ["*.txt"],
                             "fix": ["{python}", "-c", fix, "{files}"], "command": ["{python}", "-c", check, "{files}"]}]}
        (self.project / ".claude" / "hooks").mkdir(parents=True)
        (self.project / ".claude" / "hooks" / "checks.json").write_text(json.dumps(rules), encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "Add the demo check")
        self.git("branch", "-f", "main", "HEAD")  # The check is part of the base, not of the change.
        self.commit("notes.txt", "BAD = 1\n")

        # Without --fix, the check fails. With --fix, the fix runs first, and the check passes.
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 1, output)
        self.assertIn("failed: Demo lint", output)
        code, output = self.run_checks("--base", "main", "--fix")
        self.assertEqual(code, 0, output)
        self.assertIn("FIXED  notes.txt", output)
        self.assertIn("1 file(s) have lint fixes that are not committed. Commit them.", output)
        self.assertEqual((self.project / "notes.txt").read_text(encoding="utf-8"), "GOOD = 1\n")

        # A push never changes the code that it sends.
        code, output = self.run_checks("--pre-push", "--fix")
        self.assertEqual(code, 2, output)
        self.assertIn("--fix does not run in a push", output)

    def test_warning_of_a_passing_check_goes_to_the_warnings_file_one_time(self) -> None:
        self.commit("docs/guide.md", "# Guide\n\nYou should run the check before each merge.\n")
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 0, output)
        self.assertIn("1 warning(s) wait for the owner's review in .agents/warnings.md.", output)
        warnings = (self.project / ".agents" / "warnings.md").read_text(encoding="utf-8")
        self.assertRegex(warnings, r"\n- \d{4}-\d{2}-\d{2} Writing: WARN docs/guide.md:3: ")
        # A second run, with the warning on a new line number, adds no line.
        self.commit("docs/guide.md", "# Guide\n\nThe guide.\n\nYou should run the check before each merge.\n")
        code, output = self.run_checks("--base", "main")
        self.assertIn("1 warning(s) wait", output)
        self.assertEqual((self.project / ".agents" / "warnings.md").read_text(encoding="utf-8"), warnings)

    def test_check_result_for_the_reviewer_goes_to_the_warnings_file(self) -> None:
        self.commit("package.json", "{}\n")
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 0, output)
        warnings = (self.project / ".agents" / "warnings.md").read_text(encoding="utf-8")
        self.assertIn("Diff checks: CHECK CR13 package.json: Dependency file changed.", warnings)

    def test_change_without_warnings_writes_no_warnings_file(self) -> None:
        self.commit("docs/guide.md", "# Guide\n\nRun the check before each merge.\n")
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 0, output)
        self.assertNotIn("warning(s) wait", output)
        self.assertFalse((self.project / ".agents" / "warnings.md").exists())

    def test_missing_gitleaks_blocks_and_asks_for_the_install(self) -> None:
        (self.bin / "gitleaks").unlink()
        self.commit("docs/guide.md", "# Guide\n\nRun the check before each merge.\n")
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 3, output)
        self.assertIn("MERGE CHECKS STOPPED: no check ran. 1 tool(s) are missing:", output)
        self.assertIn("MISSING DEPENDENCY gitleaks (needed by: Secret scan (Gitleaks)): brew install gitleaks", output)
        self.assertIn("Do you want to install it, or should I?", output)
        self.assertNotIn("PASS ", output)

    # Add a fake program to the bin folder. It prints the text and exits with the code.
    def fake_program(self, name: str, text: str = "", code: int = 0) -> None:
        path = self.bin / name
        path.write_text(f"#!/bin/sh\necho \"{text}\"\nexit {code}\n", encoding="utf-8")
        path.chmod(0o755)

    def test_test_header_runs_the_test(self) -> None:
        self.fake_program("wcag-check")
        self.commit("tests/wcag/contrast.js", "// needs: wcag-check\n// run: wcag-check tests/wcag/contrast.js\n")
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 0, output)
        self.assertRegex(output, r"PASS +[0-9.]+s +Test tests/wcag/contrast.js")

    def test_missing_tool_in_a_header_stops_before_any_check(self) -> None:
        self.fake_program("wcag-check")
        self.commit("tests/wcag/contrast.js", "// needs: wcag-check, no-such-tool\n// run: wcag-check\n")
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 3, output)
        self.assertIn("MISSING DEPENDENCY no-such-tool (needed by: Test tests/wcag/contrast.js)", output)
        self.assertNotIn("PASS ", output)

    def test_installed_package_counts_as_a_tool(self) -> None:
        self.fake_program("wcag-check")
        (self.project / "node_modules" / "@axe-core" / "playwright").mkdir(parents=True)
        self.commit("tests/wcag/contrast.js", "/* needs: @axe-core/playwright */\n/* run: wcag-check */\n")
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 0, output)

    def test_not_found_error_is_a_missing_tool_not_a_failed_test(self) -> None:
        self.fake_program("pyrunner", "ModuleNotFoundError: No module named 'yaml'", 1)
        self.commit("tests/test_config.py", "# needs: pyrunner\n# run: pyrunner tests/test_config.py\n")
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 3, output)
        self.assertIn("STOPPED: Test tests/test_config.py needs yaml, and yaml is missing.", output)
        self.assertIn("Add yaml to the needs: line of the test.", output)

    def test_yaml_run_line_without_a_comment_is_not_a_test(self) -> None:
        self.commit(".github/workflows/ci.yml", "jobs:\n  test:\n    needs: build\n    run: no-such-tool\n")
        code, output = self.run_checks("--base", "main")
        self.assertEqual(code, 0, output)
        self.assertNotIn("no-such-tool", output)

    def test_pre_push_checks_the_commits_after_the_remote_commit(self) -> None:
        base = subprocess.run(["git", "rev-parse", "main"], cwd=self.project, capture_output=True, text=True).stdout.strip()
        self.commit("docs/guide.md", "# Guide\n\n" + " ".join(["word"] * 40) + ".\n")
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.project, capture_output=True, text=True).stdout.strip()
        code, output = self.run_checks("--pre-push", stdin=f"refs/heads/change {head} refs/heads/change {base}\n")
        self.assertEqual(code, 1, output)
        self.assertIn("PRE-PUSH BLOCKED", output)

    def test_push_of_a_branch_that_is_not_checked_out_blocks(self) -> None:
        main = subprocess.run(["git", "rev-parse", "main"], cwd=self.project, capture_output=True, text=True).stdout.strip()
        self.commit("docs/guide.md", "# Guide\n\nRun the check before each merge.\n")
        self.git("switch", "-q", "main")
        change = subprocess.run(["git", "rev-parse", "change"], cwd=self.project, capture_output=True, text=True).stdout.strip()
        code, output = self.run_checks("--pre-push", stdin=f"refs/heads/change {change} refs/heads/change {main}\n")
        self.assertEqual(code, 1, output)
        self.assertIn("the push sends change, but that branch is not checked out", output)

    def test_push_of_a_tag_on_an_older_commit_is_not_blocked(self) -> None:
        base = subprocess.run(["git", "rev-parse", "main"], cwd=self.project, capture_output=True, text=True).stdout.strip()
        self.commit("docs/guide.md", "# Guide\n\nRun the check before each merge.\n")
        code, output = self.run_checks("--pre-push", stdin=f"refs/tags/v1 {base} refs/tags/v1 {'0' * 40}\n")
        self.assertNotIn("not checked out", output)
        self.assertEqual(code, 0, output)

    def test_push_that_only_deletes_a_branch_passes(self) -> None:
        zero = "0" * 40
        code, output = self.run_checks("--pre-push", stdin=f"(delete) {zero} refs/heads/old {'a' * 40}\n")
        self.assertEqual(code, 0, output)
        self.assertIn("Nothing to check", output)

    def test_hook_template_runs_the_script_and_blocks(self) -> None:
        hook = self.project / ".git" / "hooks" / "pre-push"
        shutil.copy(SKILL / "assets" / "pre-push-template.sh", hook)
        hook.chmod(0o755)
        (self.bin / "gitleaks").unlink()
        self.commit("docs/guide.md", "# Guide\n\nRun the check before each merge.\n")
        env = {**os.environ, "PATH": f"{self.bin}{os.pathsep}/bin{os.pathsep}/usr/bin"}
        result = subprocess.run(["sh", str(hook)], cwd=self.project, input="", capture_output=True, text=True, env=env,
                                check=False)
        self.assertEqual(result.returncode, 3, result.stdout + result.stderr)
        self.assertIn("PRE-PUSH STOPPED: no check ran.", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
