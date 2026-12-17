"""Tests for the feature documents checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the docs-features checker still finds each problem correctly.
The checker is framework/skills/docs-features/scripts/check_feature_docs.py. Projects run the checker on their feature documents.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_feature_docs.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[3] / "framework" / "skills" / "docs-features" / "scripts" / "check_feature_docs.py"
FID = "JAMES-004"
FOLDER = f"{FID}-field-history"
APPROVED = "**Status:** Approved\n**Approved by:** Owner, 2026-12-03.\n"


# Return the text of one feature document with the given items.
def document(kind: str, status: str, items: str) -> str:
    return f"# {FID}-{kind}: Field history\n\nThe {kind} document for the field history feature.\n\n{status}\n{items}"


REQ = document("REQ", APPROVED, f"**{FID}-R01** The system must save the field key.\n")
QA = document("QA", APPROVED, f"**{FID}-Q01** Saves rows.\n**Covers:** {FID}-R01\n")
SEC = document("SEC", APPROVED, f"**{FID}-S01** Only owners see rows.\n**Covers:** {FID}-R01\n")
INDEX = f"# Docs\n\n**Project code:** JAMES\n\n- [{FOLDER}](features/{FOLDER}/{FID}-REQ.md)\n"


class FeatureDocsTest(unittest.TestCase):
    """Each test builds one docs folder, changes one fact, and runs the checker."""

    def setUp(self) -> None:
        self.folder = tempfile.TemporaryDirectory()
        self.docs = Path(self.folder.name) / "docs"
        self.files = {f"{FID}-REQ.md": REQ, f"{FID}-QA.md": QA, f"{FID}-SEC.md": SEC}
        self.index = INDEX

    def tearDown(self) -> None:
        self.folder.cleanup()

    # Write the docs folder and return the exit code and the output.
    def run_check(self) -> tuple[int, str]:
        feature = self.docs / "features" / FOLDER
        feature.mkdir(parents=True, exist_ok=True)
        for name, text in self.files.items():
            (feature / name).write_text(text, encoding="utf-8")
        (self.docs / "README.md").write_text(self.index, encoding="utf-8")
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.docs)],
                                capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_missing_purpose_line_is_a_warning(self) -> None:
        self.files[f"{FID}-QA.md"] = f"# {FID}-QA: Field history\n\n{APPROVED}**{FID}-Q01** Saves rows.\n**Covers:** {FID}-R01\n"
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("QA.md: no purpose line", output)

    def test_complete_feature_passes(self) -> None:
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures; 0 warnings", output)

    def test_requirement_without_qa_case_fails(self) -> None:
        self.files[f"{FID}-QA.md"] = document("QA", APPROVED, f"**{FID}-Q01** Saves rows.\n**Covers:** {FID}-R09\n")
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("points to JAMES-004-R09, which does not exist", output)
        self.assertIn("no QA case covers this requirement", output)

    def test_case_without_covers_line_fails(self) -> None:
        self.files[f"{FID}-SEC.md"] = document("SEC", APPROVED, f"**{FID}-S01** Only owners see rows.\n")
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("has no **Covers:** line", output)

    def test_open_item_in_approved_req_fails(self) -> None:
        self.files[f"{FID}-REQ.md"] = REQ + f"\n**{FID}-O01** Which fields are audited?\n"
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("open items remain", output)

    def test_wrong_file_name_fails(self) -> None:
        self.files["JAMES-004-NOTES.md"] = "# Notes\n"
        code, output = self.run_check()
        self.assertEqual(code, 1, output)

    def test_index_without_feature_fails(self) -> None:
        self.index = "# Docs\n\n**Project code:** JAMES\n"
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn(f"does not list {FOLDER}", output)

    def test_no_features_folder_is_exit_2(self) -> None:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.docs)],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
