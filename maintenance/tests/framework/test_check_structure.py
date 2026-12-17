"""Tests for the Python and PHP structure checkers.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the structure checkers still flag long and complex functions correctly.
The checkers are framework/skills/python/scripts/check_py_structure.py and
framework/skills/php/scripts/check_php_structure.php. Projects run the checkers on their own code.
The PHP tests are skipped when php is not installed.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_structure.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SKILLS = Path(__file__).resolve().parents[3] / "framework" / "skills"
PY_SCRIPT = SKILLS / "python" / "scripts" / "check_py_structure.py"
PHP_SCRIPT = SKILLS / "php" / "scripts" / "check_php_structure.php"
PHP = shutil.which("php")


# A missing tool fails the test. The message names the tool and its install command, so that the owner can decide.
def require(test: unittest.TestCase, ready: object, tool: str, install: str) -> None:
    """Fail with MISSING DEPENDENCY when the tool is not ready."""
    if not ready:
        test.fail(f"MISSING DEPENDENCY: {tool}. The test did not run. Ask the owner to approve the install: {install}")

# A function body of 70 lines is over the 60-line review limit.
PY_SMALL = "def small(x):\n    return x + 1\n"
PY_BIG = "def big(x):\n" + "".join(f"    x += {i}\n" for i in range(70)) + "    return x\n"
PY_REVIEWED = "# structure-reviewed: one table of steps\n" + PY_BIG
PHP_SMALL = "<?php\nfunction small($x) { return $x + 1; }\n"
PHP_BIG = "<?php\nfunction big($x)\n{\n" + "".join(f"    $x += {i};\n" for i in range(70)) + "    return $x;\n}\n"
PHP_REVIEWED = "<?php\n/**\n * structure-reviewed: one table of steps\n */\n" + PHP_BIG.removeprefix("<?php\n")


class StructureTest(unittest.TestCase):
    """Each test writes one source file and runs the matching checker on that source file."""

    def setUp(self) -> None:
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)

    def tearDown(self) -> None:
        self.folder.cleanup()

    # Write one file, run the checker, and return the exit code and the output.
    def run_check(self, command: list[str], name: str, text: str) -> tuple[int, str]:
        path = self.root / name
        path.write_text(text, encoding="utf-8")
        result = subprocess.run([*command, str(path)], capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def py(self, text: str) -> tuple[int, str]:
        return self.run_check([sys.executable, "-I", str(PY_SCRIPT)], "code.py", text)

    def php(self, text: str) -> tuple[int, str]:
        return self.run_check([PHP, str(PHP_SCRIPT)], "code.php", text)

    def test_python_small_function_passes(self) -> None:
        code, output = self.py(PY_SMALL)
        self.assertEqual(code, 0, output)

    def test_python_long_function_needs_review(self) -> None:
        code, output = self.py(PY_BIG)
        self.assertEqual(code, 1, output)
        self.assertIn("function big: 72 lines (over 60)", output)

    def test_python_reviewed_function_passes(self) -> None:
        code, output = self.py(PY_REVIEWED)
        self.assertEqual(code, 0, output)
        self.assertIn("1 reviewed", output)

    def test_python_missing_path_is_exit_2(self) -> None:
        result = subprocess.run([sys.executable, "-I", str(PY_SCRIPT), str(self.root / "none.py")],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)

    def test_php_small_function_passes(self) -> None:
        require(self, PHP, "php", "brew install php")
        code, output = self.php(PHP_SMALL)
        self.assertEqual(code, 0, output)

    def test_php_long_function_needs_review(self) -> None:
        require(self, PHP, "php", "brew install php")
        code, output = self.php(PHP_BIG)
        self.assertEqual(code, 1, output)
        self.assertIn("function big: 74 lines (over 60)", output)

    def test_php_reviewed_function_passes(self) -> None:
        require(self, PHP, "php", "brew install php")
        code, output = self.php(PHP_REVIEWED)
        self.assertEqual(code, 0, output)
        self.assertIn("1 reviewed", output)

    def test_php_missing_path_is_exit_2(self) -> None:
        require(self, PHP, "php", "brew install php")
        result = subprocess.run([PHP, str(PHP_SCRIPT), str(self.root / "none")],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
