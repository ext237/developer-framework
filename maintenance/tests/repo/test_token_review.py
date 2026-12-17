"""Tests for the token review script.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

The script is maintenance/scripts/token_review.py. The procedure is maintenance/token-review.md.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/repo/test_token_review.py
    Run all the repo tests:  python3 -B -m unittest discover -s maintenance/tests/repo
"""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "token_review.py"


# Run one command of the script and return the exit code and the output
def run(*args: str) -> tuple[int, str]:
    result = subprocess.run(
        [sys.executable, "-I", str(SCRIPT), *args],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode, result.stdout + result.stderr


class OpenItemsTest(unittest.TestCase):

    # Write a review file with the given open items text
    def check(self, body: str) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "token-review.md"
            path.write_text(f"# Token review\n\n## Open items\n\n{body}\n\n## Decisions\n\n- One.\n", encoding="utf-8")
            return run("open-items", "--file", str(path))

    def test_none_passes(self) -> None:
        code, out = self.check("None.")
        self.assertEqual(code, 0, out)

    def test_open_item_fails(self) -> None:
        code, out = self.check("1. Cut the long example in `css`.")
        self.assertEqual(code, 1, out)
        self.assertIn("open items", out)

    def test_missing_section_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "token-review.md"
            path.write_text("# Token review\n", encoding="utf-8")
            code, out = run("open-items", "--file", str(path))
        self.assertEqual(code, 1, out)

    def test_real_file_passes(self) -> None:
        code, out = run("open-items")
        self.assertEqual(code, 0, out)


class MeasureTest(unittest.TestCase):

    def test_measure_shows_each_order(self) -> None:
        code, out = run("measure")
        self.assertEqual(code, 0, out)
        for order in ("1-always", "2-description", "3-skill-body", "4-on-demand"):
            self.assertIn(order, out)

    def test_compare_finds_a_changed_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "base.tsv"
            code, out = run("measure", "--write", str(path))
            self.assertEqual(code, 0, out)

            # Make one row of the baseline smaller, so the file shows as changed
            lines = path.read_text(encoding="utf-8").splitlines()
            order, name, size = lines[1].split("\t")
            lines[1] = f"{order}\t{name}\t{int(size) - 10}"
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")

            code, out = run("compare", "--baseline", str(path))
        self.assertEqual(code, 0, out)
        self.assertIn(name, out)
        self.assertIn("+10", out)

    def test_compare_without_baseline_fails(self) -> None:
        code, out = run("compare", "--baseline", "/nonexistent/base.tsv")
        self.assertEqual(code, 1, out)


if __name__ == "__main__":
    unittest.main()
