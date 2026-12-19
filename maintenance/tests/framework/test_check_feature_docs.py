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


SPEC = f"""# {FID}-FEATURE: Field history

The feature spec for the field history feature.

**Status:** Approved
**Approved by:** Owner, 2026-12-03.
**Clarity check:** Review agent, 2026-12-02.

## Goal

Owners see who changed each field.

## Digest and open items

**Digest:** The system saves the key of each changed field.

None.

## Scope

**Included:**

- The field key.

**Not included:**

- Old values. Reason: not needed by the owner.

## Actors

| Role | Can | Must not |
| --- | --- | --- |
| Owner | See the history. | Change the history. |

## Data

**Entity:** `field_change` (existing)

| Field | Type | Required | Limits | Sensitivity |
| --- | --- | --- | --- | --- |
| `field_key` | text | Yes | A known key | Internal |

**States:** None.

## Requirements

**{FID}-R01** The system must save the field key.

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| 2026-12-01 | First version. | New feature. |

## Related

References only. These are not work for this feature.

None.
"""
UX_STATES = "| First use | Text. |\n| Empty | Text. |\n| Loading | Spinner. |\n| Partial | One row. |\n| Normal | Rows. |\n| Error | Text. |\n| No permission | Text. |\n"
QA = document("QA", APPROVED, f"**{FID}-Q01** Saves rows.\n**Covers:** {FID}-R01\n")
SEC = document("SEC", APPROVED, f"**{FID}-S01** Only owners see rows.\n**Covers:** {FID}-R01\n")
INDEX = f"# Docs\n\n**Project code:** JAMES\n\n- [{FOLDER}](features/{FOLDER}/{FID}-FEATURE.md)\n"


class FeatureDocsTest(unittest.TestCase):
    """Each test builds one docs folder, changes one fact, and runs the checker."""

    def setUp(self) -> None:
        self.folder = tempfile.TemporaryDirectory()
        self.docs = Path(self.folder.name) / "docs"
        self.files = {f"{FID}-FEATURE.md": SPEC, f"{FID}-QA.md": QA, f"{FID}-SEC.md": SEC}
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

    def test_requirement_count_alone_does_not_warn(self) -> None:
        for count in (20, 21, 25, 26):
            with self.subTest(count=count):
                requirements = "\n".join(
                    f"**{FID}-R{number:02d}** The system must record the changed field."
                    for number in range(2, count + 1)
                )
                self.files[f"{FID}-FEATURE.md"] = SPEC.replace("\n## Changes", f"\n{requirements}\n\n## Changes")
                coverage = ", ".join(f"{FID}-R{number:02d}" for number in range(1, count + 1))
                self.files[f"{FID}-QA.md"] = QA.replace(f"**Covers:** {FID}-R01", f"**Covers:** {coverage}")
                code, output = self.run_check()
                self.assertEqual(code, 0, output)
                self.assertIn("0 failures; 0 warnings", output)

    def test_open_item_count_still_warns_in_draft(self) -> None:
        items = "\n".join(f"**{FID}-O{number:02d}** Which fields are audited?" for number in range(1, 7))
        self.files[f"{FID}-FEATURE.md"] = SPEC.replace("None.\n\n## Scope", f"{items}\n\n## Scope")
        for name, text in self.files.items():
            self.files[name] = text.replace("**Status:** Approved", "**Status:** Draft")
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("6 open items, more than 5", output)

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
        self.files[f"{FID}-FEATURE.md"] = SPEC + f"\n**{FID}-O01** Which fields are audited?\n"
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

    def test_missing_section_fails(self) -> None:
        self.files[f"{FID}-FEATURE.md"] = SPEC.replace("## Actors", "## People")
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn('no "## Actors" section', output)

    def test_requirement_outside_the_five_forms_fails(self) -> None:
        self.files[f"{FID}-FEATURE.md"] = SPEC.replace("The system must save the field key.", "Save the field key.")
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("does not start with one of the five forms", output)

    def test_if_without_then_fails(self) -> None:
        self.files[f"{FID}-FEATURE.md"] = SPEC.replace("The system must save the field key.",
                                                  "[security] If the save fails, the system must show an error.")
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn('has no ", then"', output)

    def test_number_without_why_is_a_warning(self) -> None:
        self.files[f"{FID}-FEATURE.md"] = SPEC.replace("must save the field key.", "must save the field key within 5 seconds.")
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("has a number but no **Why:** line", output)

    def test_why_line_stops_the_number_warning(self) -> None:
        self.files[f"{FID}-FEATURE.md"] = SPEC.replace("must save the field key.",
                                                  "must save the field key within 5 seconds.\n**Why:** The client contract.")
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertNotIn("no **Why:** line", output)

    def test_unknown_sensitivity_fails(self) -> None:
        self.files[f"{FID}-FEATURE.md"] = SPEC.replace("| A known key | Internal |", "| A known key | Private |")
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("sensitivity must be one of", output)

    def test_approved_req_without_clarity_date_fails(self) -> None:
        self.files[f"{FID}-FEATURE.md"] = SPEC.replace("Review agent, 2026-12-02.", "Not done.")
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("but **Clarity check:** is not", output)

    def test_broken_related_link_fails(self) -> None:
        self.files[f"{FID}-FEATURE.md"] = SPEC.replace("feature.\n\nNone.\n", "feature.\n\n| [Other](../JAMES-009-x/JAMES-009-FEATURE.md) | Related | Same data. |\n")
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("Related link ../JAMES-009-x/JAMES-009-FEATURE.md does not exist", output)

    def test_new_entity_without_design_is_a_warning(self) -> None:
        self.files[f"{FID}-FEATURE.md"] = SPEC.replace("(existing)", "(new)")
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("no DESIGN document", output)

    def test_ux_without_partial_state_fails(self) -> None:
        self.files[f"{FID}-UX.md"] = document("UX", APPROVED, f"**{FID}-U01** List.\n**Supports:** {FID}-R01\n\n"
                                              + UX_STATES.replace("| Partial | One row. |\n", ""))
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn('no "Partial" row', output)

    def test_defects_file_needs_no_status(self) -> None:
        self.files[f"{FID}-DEFECTS.md"] = (f"# {FID}-DEFECTS: Field history\n\nThe defects of the feature.\n\n"
                                           f"**{FID}-D01** The key is empty.\n\n**State:** Open\n")
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures", output)

    def test_no_features_folder_is_exit_2(self) -> None:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.docs)],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
