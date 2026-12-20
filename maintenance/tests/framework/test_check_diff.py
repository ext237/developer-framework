"""Tests for the diff checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the code-review diff checker finds each mechanical problem in the added lines, and
does not report correct code. The checker is framework/skills/code-review/scripts/check_diff.py.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_diff.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[3] / "framework" / "skills" / "code-review" / "scripts" / "check_diff.py"


# A missing tool fails the test. The message names the tool and its install command, so that the owner can decide.
def require(test: unittest.TestCase, ready: object, tool: str, install: str) -> None:
    """Fail with MISSING DEPENDENCY when the tool is not ready."""
    if not ready:
        test.fail(f"MISSING DEPENDENCY: {tool}. The test did not run. Ask the owner to approve the install: {install}")


# Build the diff text for one file that the change adds lines to.
def file_diff(path: str, lines: list[str], status: str = "modified", removed: list[str] | None = None) -> str:
    header = [f"diff --git a/{path} b/{path}"]
    if status == "added":
        header += ["new file mode 100644", "--- /dev/null", f"+++ b/{path}"]
    elif status == "deleted":
        header += ["deleted file mode 100644", f"--- a/{path}", "+++ /dev/null"]
    else:
        header += [f"--- a/{path}", f"+++ b/{path}"]
    removed = removed or []
    body = [f"@@ -10,{len(removed)} +10,{len(lines)} @@"] + [f"-{line}" for line in removed] + [f"+{line}" for line in lines]
    return "\n".join(header + body) + "\n"


class CheckDiffTest(unittest.TestCase):
    """Each test sends a diff on standard input, or runs the checker in a temporary Git repository."""

    # Run the checker on a diff, and return the exit code and the output.
    def run_diff(self, diff: str, root: Path | None = None) -> tuple[int, str]:
        command = [sys.executable, "-I", str(SCRIPT), "--diff", "-"]
        if root:
            command += ["--root", str(root)]
        result = subprocess.run(command, input=diff, capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    # Assert that one line gives the check ID, and that the exit code matches the level.
    def assert_finds(self, path: str, line: str, check: str, level: str = "FAIL") -> None:
        code, output = self.run_diff(file_diff(path, [line]))
        self.assertIn(f"{level} {check} {path}:10", output, line)
        self.assertEqual(code, 1 if level == "FAIL" else 0, output)

    # Assert that the lines give no result.
    def assert_clean(self, path: str, lines: list[str]) -> None:
        code, output = self.run_diff(file_diff(path, lines))
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures; 0 checks", output, output)

    def test_conflict_marker(self) -> None:
        self.assert_finds("src/app.py", "<" * 7 + " HEAD", "CR01")

    def test_suppression_needs_a_reason(self) -> None:
        self.assert_finds("src/app.js", "// eslint-disable-next-line no-console", "CR02")
        self.assert_finds("src/app.py", "import os  # noqa: F401", "CR02")
        self.assert_finds("src/app.ts", "// @ts-ignore", "CR02")
        self.assert_clean("src/app.js", ["// eslint-disable-next-line no-console -- the CLI prints its result"])
        self.assert_clean("src/app.py", ["import os  # noqa: F401  # Reason: the plugin loader needs the import"])
        self.assert_clean("src/app.py", ["# Reason: the plugin loader needs the import", "import os  # noqa: F401"])

    def test_note_needs_an_id(self) -> None:
        self.assert_finds("src/app.py", "# TODO: fix the export", "CR03")
        self.assert_finds("src/app.php", "// FIXME later", "CR03")
        self.assert_clean("src/app.py", ["# TODO(JAMES-004-T03): add the archive filter"])
        self.assert_clean("src/app.py", ["# FIXME JAMES-DEF-007: remove the guard"])
        self.assert_clean("src/app.js", ["// HACK #482: the vendor library returns a string"])

    def test_debug_statement(self) -> None:
        self.assert_finds("src/app.js", "    debugger;", "CR04")
        self.assert_finds("src/app.py", "breakpoint()", "CR04")
        self.assert_finds("src/app.php", "var_dump($order);", "CR04")
        self.assert_finds("src/app.php", "dd($order);", "CR04")
        self.assert_clean("src/app.php", ["$text = print_r($order, true);", "$this->add($order);"])

    def test_empty_catch_needs_a_comment(self) -> None:
        self.assert_finds("src/app.js", "try { run(); } catch (error) {}", "CR05")
        self.assert_finds("src/app.py", "except ValueError: pass", "CR05")
        code, output = self.run_diff(file_diff("src/app.py", ["try:", "    run()", "except ValueError:", "    pass"]))
        self.assertIn("FAIL CR05 src/app.py:13", output)
        self.assertEqual(code, 1)
        self.assert_clean("src/app.py", ["except ValueError:", "    pass  # An empty value is valid input."])
        self.assert_clean("src/app.js", ["} catch (error) {}  // The cache is optional."])

    def test_local_path(self) -> None:
        self.assert_finds("src/config.py", 'ROOT = "/Users/sam/projects/shop"', "CR06")
        self.assert_finds("README.md", "Open C:\\Users\\sam\\shop.", "CR06")
        self.assert_clean("README.md", ["Example: /Users/you/projects/shop"])

    def test_synthetic_macos_path_is_allowed_only_in_tests(self) -> None:
        fixture = 'let folder = "/Users/test/PDFs"'
        test_path = "ClerkKit/Tests/ClerkStorageTests/SettingsStoreTests.swift"
        self.assert_clean(test_path, [fixture])
        self.assert_finds("ClerkKit/Sources/ClerkStorage/SettingsStore.swift", fixture, "CR06")
        self.assert_finds(test_path, fixture + ' + "/Users/sam/PDFs"', "CR06")

    def test_focused_and_skipped_tests(self) -> None:
        self.assert_finds("tests/e2e/login.spec.ts", "test.only('logs in', async () => {", "CR07")
        self.assert_finds("tests/unit/test_app.py", "@pytest.mark.skip", "CR08", "CHECK")
        self.assert_finds("src/cart.test.js", "it.skip('adds an item', () => {", "CR08", "CHECK")
        self.assert_clean("src/app.js", ["const only = list.only(item);"])

    def test_fixed_wait_in_tests_only(self) -> None:
        self.assert_finds("tests/e2e/login.spec.ts", "await page.waitForTimeout(2000);", "CR09")
        self.assert_finds("tests/unit/test_app.py", "time.sleep(1)", "CR09")
        self.assert_clean("src/worker.py", ["time.sleep(1)"])

    def test_removed_tests(self) -> None:
        diff = file_diff("tests/unit/test_app.py", ["def test_total():"], removed=["def test_total():", "def test_empty():"])
        code, output = self.run_diff(diff)
        self.assertIn("CHECK CR10 tests/unit/test_app.py: 1 fewer tests", output)
        self.assertEqual(code, 0, output)
        code, output = self.run_diff(file_diff("tests/unit/test_app.py", [], status="deleted"))
        self.assertIn("CHECK CR10 tests/unit/test_app.py: Test file deleted", output)

    def test_generated_and_catch_all_files(self) -> None:
        for path in ("dist/app.js", "src/__pycache__/app.cpython-312.pyc", "logs/debug.log", "web/app.min.js"):
            code, output = self.run_diff(file_diff(path, ["x"], status="added"))
            self.assertIn(f"FAIL CR11 {path}:", output, path)
        code, output = self.run_diff(file_diff("src/utils.py", ["x = 1"], status="added"))
        self.assertIn("FAIL CR12 src/utils.py:", output)
        code, output = self.run_diff(file_diff("src/date_format.py", ["x = 1"], status="added"))
        self.assertEqual(code, 0, output)

    def test_dependency_file(self) -> None:
        code, output = self.run_diff(file_diff("package.json", ['    "left-pad": "1.3.0",']))
        self.assertIn("CHECK CR13 package.json:", output)
        self.assertEqual(code, 0, output)

    # Make a project root that setup installed. The framework folder checks apply only in such a project.
    def installed_root(self) -> Path:
        root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, root, True)
        (root / ".agents").mkdir()
        (root / ".agents" / "setup.json").write_text("{}", encoding="utf-8")
        return root

    def test_framework_path_in_project_code(self) -> None:
        root = self.installed_root()
        for path, line in (("web/app.js", "import { notice } from '../.agents/skills/ui-components/assets/notice/notice.js';"),
                           ("src/page.php", "<link rel=\"stylesheet\" href=\".claude/skills/css/assets/tokens.css\">"),
                           ("docs/project/patterns.md", "Source: `.agents/skills/ui-components/assets/notice/`")):
            code, output = self.run_diff(file_diff(path, [line]), root)
            self.assertIn(f"FAIL CR14 {path}:10", output, line)
        for path, line in ((".github/workflows/checks.yml", "      - run: python3 -I .agents/skills/code-review/scripts/check_diff.py"),
                           ("AGENTS.md", "- **Skills folders:** `.agents/skills/` for Codex."),
                           ("src/config.py", 'SETTINGS = "my.agents/skills"')):
            code, output = self.run_diff(file_diff(path, [line]), root)
            self.assertEqual(code, 0, output)

    def test_framework_source_has_no_framework_path_checks(self) -> None:
        self.assert_clean("setup/install.py", ['CLAUDE_SKILLS = ".claude/skills"'])

    # The fake secrets are built at run time, so that the secret scan does not find them in this file.
    def test_secret_in_any_file(self) -> None:
        fakes = (
            ("src/aws.py", 'KEY_ID = "' + "AKIA" + "Q" * 16 + '"'),
            ("web/app.js", "const token = '" + "ghp_" + "a1" * 18 + "';"),
            ("src/mail.php", "$key = '" + "key-" + "0f" * 16 + "';"),
            ("config/app.yml", "api_key: \"" + "Zq7" * 6 + "\""),
            ("docs/setup.md", "-----BEGIN " + "PRIVATE KEY-----"),
        )
        google = "AIza" + "B1" * 17 + "c"
        mailgun = "key-" + "0f" * 16
        aws = "AKIA" + "Q" * 16
        fakes += (
            ("web/map.html", '<script src="https://maps.example.com/api.js?key=' + google + '"></script>'),
            ("src/mail.php", "<?php $mg = '" + mailgun + "'; ?>"),
            ("web/app.js", "const url = `${base}/send?key=" + mailgun + "`;"),
            ("src/aws.py", 'AWS = "' + aws + '"  # not an example'),
            ("wp-config.php", "define( 'DB_PASSWORD', '" + "Zq7" * 6 + "' );"),
            ("wp-config.php", "define( 'SECURE_AUTH_SALT', '" + "h4" * 12 + "' );"),
            ("src/config.php", "$config['api_key'] => '" + "Zq7" * 6 + "',"),
        )
        for path, line in fakes:
            self.assert_finds(path, line, "CR16")
        self.assert_clean("src/settings.py", ['API_KEY = os.environ["MAILGUN_API_KEY"]', 'api_key = "your-api-key-here-from-mailgun"',
                                              'token: "${GITHUB_TOKEN}"', 'password = "' + "x" * 20 + '"'])

    def test_gitleaks_allowlist_file_fails(self) -> None:
        for path in (".gitleaks.toml", "config/.gitleaksignore"):
            code, output = self.run_diff(file_diff(path, ["x"], status="added"))
            self.assertIn(f"FAIL CR16 {path}:", output, path)

    def test_project_ignore_patterns_do_not_skip_secrets(self) -> None:
        root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, root, True)
        (root / ".agents").mkdir()
        (root / ".agents" / "check-diff.json").write_text('{"ignore": ["tests/fixtures/**"]}', encoding="utf-8")
        code, output = self.run_diff(file_diff("tests/fixtures/keys.py", ['KEY = "' + "AKIA" + "Q" * 16 + '"']), root)
        self.assertEqual(code, 1, output)
        self.assertIn("FAIL CR16 tests/fixtures/keys.py:10", output)

    def test_new_file_in_a_framework_folder(self) -> None:
        root = self.installed_root()
        code, output = self.run_diff(file_diff(".agents/skills/ui-components/assets/notice/my-page.js", ["x"], status="added"), root)
        self.assertIn("CHECK CR15 .agents/skills/ui-components/assets/notice/my-page.js:", output)
        self.assertEqual(code, 0, output)
        code, output = self.run_diff(file_diff(".claude/hooks/state/usage.jsonl", ["{}"], status="added"), root)
        self.assertNotIn("CR15", output)

    def test_code_checks_skip_documents(self) -> None:
        self.assert_clean("docs/notes.md", ["TODO: write the guide", "Run `debugger;` in the console."])

    def test_project_ignore_patterns(self) -> None:
        root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, root, True)
        (root / ".agents").mkdir()
        (root / ".agents" / "check-diff.json").write_text('{"ignore": ["tests/fixtures/**"]}', encoding="utf-8")
        code, output = self.run_diff(file_diff("tests/fixtures/paths.py", ['HOME = "/Users/sam/"']), root)
        self.assertEqual(code, 0, output)

    def test_git_diff_from_the_base_branch(self) -> None:
        require(self, shutil.which("git"), "git", "brew install git")
        root = Path(os.path.realpath(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, root, True)
        git = ["git", "-C", str(root), "-c", "user.name=Test", "-c", "user.email=test@example.com"]
        subprocess.run(git + ["init", "-q", "-b", "main"], check=True)
        (root / "app.py").write_text("x = 1\n", encoding="utf-8")
        subprocess.run(git + ["add", "."], check=True)
        subprocess.run(git + ["commit", "-q", "-m", "base"], check=True)
        subprocess.run(git + ["checkout", "-q", "-b", "work"], check=True)
        (root / "app.py").write_text("x = 1\nbreakpoint()\n", encoding="utf-8")
        subprocess.run(git + ["commit", "-q", "-am", "work"], check=True)
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--root", str(root)], capture_output=True, text=True, check=False)
        self.assertIn("FAIL CR04 app.py:2", result.stdout)
        self.assertEqual(result.returncode, 1)
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--root", str(root), "--base", "nothing"],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2)

    # A ".gitattributes" line with "-diff" shows a file as binary in "git diff". The checker must still read it.
    def test_secret_in_a_file_marked_binary_is_found(self) -> None:
        require(self, shutil.which("git"), "git", "brew install git")
        root = Path(os.path.realpath(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, root, True)
        git = ["git", "-C", str(root), "-c", "user.name=Test", "-c", "user.email=test@example.com"]
        subprocess.run(git + ["init", "-q", "-b", "main"], check=True)
        subprocess.run(git + ["commit", "-q", "--allow-empty", "-m", "base"], check=True)
        subprocess.run(git + ["checkout", "-q", "-b", "work"], check=True)
        (root / ".gitattributes").write_text("*.py -diff\n", encoding="utf-8")
        (root / "leak.py").write_text('TOKEN = "' + "ghp_" + "a1" * 18 + '"\n', encoding="utf-8")
        subprocess.run(git + ["add", "."], check=True)
        subprocess.run(git + ["commit", "-q", "-m", "work"], check=True)
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--root", str(root)], capture_output=True, text=True, check=False)
        self.assertIn("FAIL CR16 leak.py:1", result.stdout)

    def test_binary_file_in_the_change_does_not_stop_the_script(self) -> None:
        require(self, shutil.which("git"), "git", "brew install git")
        root = Path(os.path.realpath(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, root, True)
        git = ["git", "-C", str(root), "-c", "user.name=Test", "-c", "user.email=test@example.com"]
        subprocess.run(git + ["init", "-q", "-b", "main"], check=True)
        subprocess.run(git + ["commit", "-q", "--allow-empty", "-m", "base"], check=True)
        subprocess.run(git + ["checkout", "-q", "-b", "work"], check=True)
        (root / "logo.png").write_bytes(b"\x89PNG\r\n\x1a\n" + bytes(range(256)) * 8)
        subprocess.run(git + ["add", "."], check=True)
        subprocess.run(git + ["commit", "-q", "-m", "work"], check=True)
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--root", str(root)], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 failures", result.stdout)


if __name__ == "__main__":
    unittest.main()
