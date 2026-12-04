"""Tests for the JavaScript structure checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the JavaScript structure checker still flags long and complex functions correctly.
The checker is framework/skills/javascript/scripts/check_js_structure.cjs. Projects run the checker on their
JavaScript and TypeScript code.

The checker needs the @babel/parser package. Most tests in this test file are skipped until the owner
approves the install of the packages in maintenance/package.json: cd maintenance && npm ci --ignore-scripts

How to run this test file:
    Run this test file before each merge of the developer-framework repository.

    Run this test file only:  python3 -I maintenance/tests/test_check_js_structure.py
    Run all maintenance tests:  python3 -B -m unittest discover -s maintenance/tests
"""

from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / "framework" / "skills" / "javascript" / "scripts" / "check_js_structure.cjs"
MAINTENANCE = ROOT / "maintenance"
NODE = shutil.which("node")
HAS_PARSER = (MAINTENANCE / "node_modules" / "@babel" / "parser").is_dir()

# A function body of 70 lines is over the 60-line review limit.
SMALL = "function small(x) {\n    return x + 1;\n}\n"
BIG = "function big(x) {\n" + "".join(f"    x += {i};\n" for i in range(70)) + "    return x;\n}\n"
REVIEWED = "// structure-reviewed: one table of steps\n" + BIG
TYPESCRIPT = "export function typed(x: number): number {\n    return x + 1;\n}\n"


@unittest.skipUnless(NODE, "node is not installed")
class JsStructureTest(unittest.TestCase):
    """Each test writes one source file and runs the checker on that source file."""

    def setUp(self) -> None:
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)

    def tearDown(self) -> None:
        self.folder.cleanup()

    # Write one source file and run the checker. The checker finds @babel/parser from its working folder.
    def run_check(self, name: str, text: str, folder: Path = MAINTENANCE) -> tuple[int, str]:
        path = self.root / name
        path.write_text(text, encoding="utf-8")
        result = subprocess.run([NODE, str(CHECKER), str(path)], cwd=folder,
                                capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_missing_parser_is_exit_2(self) -> None:
        code, output = self.run_check("code.js", SMALL, folder=self.root)
        self.assertEqual(code, 2, output)
        self.assertIn('"@babel/parser" package is not installed', output)

    @unittest.skipUnless(HAS_PARSER, "@babel/parser is not installed in maintenance/")
    def test_small_function_passes(self) -> None:
        code, output = self.run_check("code.js", SMALL)
        self.assertEqual(code, 0, output)

    @unittest.skipUnless(HAS_PARSER, "@babel/parser is not installed in maintenance/")
    def test_long_function_needs_review(self) -> None:
        code, output = self.run_check("code.js", BIG)
        self.assertEqual(code, 1, output)
        self.assertIn("function big:", output)
        self.assertIn("(over 60)", output)

    @unittest.skipUnless(HAS_PARSER, "@babel/parser is not installed in maintenance/")
    def test_reviewed_function_passes(self) -> None:
        code, output = self.run_check("code.js", REVIEWED)
        self.assertEqual(code, 0, output)
        self.assertIn("1 reviewed", output)

    @unittest.skipUnless(HAS_PARSER, "@babel/parser is not installed in maintenance/")
    def test_typescript_file_is_read(self) -> None:
        code, output = self.run_check("code.ts", TYPESCRIPT)
        self.assertEqual(code, 0, output)
        self.assertIn("1 files", output)


if __name__ == "__main__":
    unittest.main()
