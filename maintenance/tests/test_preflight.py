"""Verify that required development preflight checks reject deliberate defects."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "framework" / "standards" / "shared" / "tools" / "check_documentation.py"
TASK = ROOT / "framework" / "standards" / "shared" / "tools" / "check_task.py"
PHP = ROOT / "framework" / "standards" / "shared" / "tools" / "check_php_structure.php"
STRUCTURE = ROOT / "framework" / "standards" / "shared" / "tools" / "check_code_structure.py"


def run(*args: str) -> subprocess.CompletedProcess[str]:
    """Run a source checker without shell expansion."""
    return subprocess.run(list(args), capture_output=True, text=True, check=False)


class PreflightTests(unittest.TestCase):
    """Check valid assignments and expected rejection paths."""

    def setUp(self) -> None:
        """Create an isolated fixture directory for every test."""
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def save(self, name: str, content: str) -> Path:
        """Save a temporary fixture with predictable contents."""
        path = self.root / name
        path.write_text(content, encoding="utf-8")
        return path

    def task(self, minutes: int = 40) -> str:
        """Return a bounded task in the current implementation template."""
        return (
            "# Task: Verify a status response\n\n"
            "## Record\n\nTASK-REP-0001; approved source REQ-REP-0001; writing reviewed.\n\n"
            "## Scope\n\nChange one controller to return a safe status response.\n\n"
            "## Dependencies\n\nApproved API contract; no new package required.\n\n"
            f"## Work estimate\n\nEstimated human work: {minutes} minutes\n\n"
            "## Verification and handoff\n\nTest allowed, denied, and invalid requests. Record tested revision.\n\n"
            "## Open Items\n\nNone.\n"
        )

    def test_document_checker_accepts_valid_markdown(self) -> None:
        """Accept short readable instructions without structure defects."""
        path = self.save("valid.md", "# Test\n\n1. Check the result.\n")
        result = run(sys.executable, str(DOC), str(path), "--json")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["failures"], [])

    def test_document_checker_rejects_multiple_faults(self) -> None:
        """Reject long steps, em dashes, and invalid heading order."""
        words = " ".join(["Verify"] + ["the"] * 22 + ["result."])
        path = self.save("invalid.md", f"# Test\n\n### Skip heading\n\n1. {words}\n\nAn em — dash.\n")
        result = run(sys.executable, str(DOC), str(path), "--json")
        failures = json.loads(result.stdout)["failures"]
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(any("limit 20" in item for item in failures))
        self.assertTrue(any("em dash" in item for item in failures))
        self.assertTrue(any("heading level" in item for item in failures))

    def test_task_checker_accepts_complete_small_task(self) -> None:
        """Accept a bounded task for independent scope review."""
        path = self.save("small.md", self.task())
        result = run(sys.executable, str(TASK), str(path), "--json")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["result"], "READY_FOR_HUMAN_REVIEW")

    def test_task_checker_returns_large_task(self) -> None:
        """Reject declared estimates that exceed one human hour."""
        path = self.save("large.md", self.task(90))
        result = run(sys.executable, str(TASK), str(path), "--json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("SPLIT REQUIRED", result.stdout)

    def test_task_checker_rejects_empty_estimate(self) -> None:
        """Reject default template estimates that lack a real assessment."""
        path = self.save("missing.md", self.task(0))
        result = run(sys.executable, str(TASK), str(path), "--json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("exceed zero", result.stdout)


    def test_task_checker_rejects_outdated_headings(self) -> None:
        """Require the live implementation-task template, not retired sections."""
        path = self.save("old.md", "# Task\n\n## Approved result\n\nDone.\n\n## Work estimate\n\nEstimated human work: 20 minutes\n")
        result = run(sys.executable, str(TASK), str(path), "--json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing or empty section: Record", result.stdout)

    def test_task_checker_ignores_fenced_headings(self) -> None:
        """Do not accept Markdown headings embedded in code examples."""
        content = self.task().replace("## Scope", "\u0060\u0060\u0060text\n## Scope\n\u0060\u0060\u0060\n\n## Not Scope")
        path = self.save("fake-scope.md", content)
        result = run(sys.executable, str(TASK), str(path), "--json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Missing or empty section: Scope", result.stdout)

    def test_document_checker_reports_empty_scope(self) -> None:
        """Do not report success when no Markdown files were checked."""
        path = self.root / "empty"
        path.mkdir()
        result = run(sys.executable, str(DOC), str(path), "--json")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(json.loads(result.stdout)["status"], "NOT_VERIFIED")

    def test_unsupported_explicit_source_is_not_ignored(self) -> None:
        """Do not silently skip explicit sources when another file is supported."""
        good = self.save("valid.py", "def result():\n    return 1\n")
        unknown = self.save("special.xyz", "external source\n")
        result = run(sys.executable, str(STRUCTURE), str(good), str(unknown))
        self.assertEqual(result.returncode, 2)
        self.assertIn("Unsupported explicit source file", result.stderr)

    def test_python_checker_detects_huge_function(self) -> None:
        """Block an oversized Python function independently of PHP."""
        source = "def enormous():\n    total = 0\n" + "    total += 1\n" * 500
        path = self.save("large.py", source + "    return total\n")
        result = run(sys.executable, str(STRUCTURE), str(path))
        self.assertEqual(result.returncode, 1)
        self.assertIn("BLOCK", result.stderr)

    def test_python_checker_accepts_small_function(self) -> None:
        """Accept a small typed Python function."""
        path = self.save("small.py", "def double(value: int) -> int:\n    return value * 2\n")
        result = run(sys.executable, str(STRUCTURE), str(path))
        self.assertEqual(result.returncode, 0)
        self.assertIn("0 failures", result.stdout)

    @unittest.skipUnless(shutil.which("node"), "Node.js not installed")
    def test_typescript_checker_detects_huge_function(self) -> None:
        """Block a long TypeScript function using the approved parser."""
        source = "function enormous(): number {\n let total = 0;\n" + " total += 1;\n" * 500
        path = self.save("large.ts", source + " return total;\n}\n")
        result = run(sys.executable, str(STRUCTURE), str(path))
        if result.returncode == 2:
            self.skipTest("Approved TypeScript parser unavailable")
        self.assertEqual(result.returncode, 1)
        self.assertIn("BLOCK", result.stderr)

    def test_oversized_stylesheet_is_blocked(self) -> None:
        """Reject a huge authored stylesheet even without a CSS function parser."""
        path = self.save("giant.css", ".item { display: block; }\n" * 2001)
        result = run(sys.executable, str(STRUCTURE), str(path))
        self.assertEqual(result.returncode, 1)
        self.assertIn("BLOCK", result.stderr)

    def test_html_requires_separate_review(self) -> None:
        """Do not report an HTML source check as verified by a function parser."""
        path = self.save("index.html", "<main><h1>Test</h1></main>\n")
        result = run(sys.executable, str(STRUCTURE), str(path))
        self.assertEqual(result.returncode, 2)
        self.assertIn("MANUAL REVIEW REQUIRED", result.stdout)

    def test_missing_source_is_rejected(self) -> None:
        """Do not declare a passing check for an absent source path."""
        result = run(sys.executable, str(STRUCTURE), str(self.root / "missing.py"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("does not exist", result.stderr)

    @unittest.skipUnless(shutil.which("php"), "PHP CLI not installed")
    def test_php_checker_detects_huge_function(self) -> None:
        """Block a source function with thousands of physical lines."""
        statements = "".join("    $total += 1;\n" for _ in range(5000))
        path = self.save("large.php", "<?php\nfunction enormous(): int {\n $total = 0;\n" + statements + "return $total;\n}\n")
        result = run("php", str(PHP), str(path))
        self.assertEqual(result.returncode, 1)
        self.assertIn("BLOCK", result.stderr)

    @unittest.skipUnless(shutil.which("php"), "PHP CLI not installed")
    def test_php_checker_accepts_small_function(self) -> None:
        """Accept an ordinary short PHP function."""
        path = self.save("short.php", "<?php\nfunction answer(): int {\n return 42;\n}\n")
        result = run("php", str(PHP), str(path))
        self.assertEqual(result.returncode, 0)
        self.assertIn("0 failures", result.stdout)

    @unittest.skipUnless(shutil.which("php"), "PHP CLI not installed")
    def test_php_checker_refuses_empty_scope(self) -> None:
        """Fail when no PHP sources were evaluated."""
        result = run("php", str(PHP), str(self.root))
        self.assertEqual(result.returncode, 1)
        self.assertIn("No PHP source", result.stderr)


if __name__ == "__main__":
    unittest.main()
