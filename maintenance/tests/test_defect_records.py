"""Exercise defect record checks against disposable project fixtures."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CHECK = (Path(__file__).resolve().parents[2] /
         "framework/standards/shared/tools/check_defect_records.py")
NAME = "req-sec-0012_def-001-unauthorized-task-modification.md"
RECORD = """# REQ-SEC-0012_DEF-001: Unauthorized task modification

## Record

- Defect ID: REQ-SEC-0012_DEF-001
- Primary requirement: REQ-SEC-0012

## Observed failure

Fixture failure.

## History

### EVT-001

- Type: REPORTED
- UTC: 2026-01-01T00:00:00Z
- Actor: synthetic-qa
- Role: QA
- Attempt: NONE
- Revision: fixture-revision
- Evidence: fixture-reference
- Details: Reproduced synthetic failure.

## Current disposition

OPEN
"""


class DefectRecordTests(unittest.TestCase):
    """Verify identity, event structure, and append-only comparison."""

    def setUp(self) -> None:
        """Prepare one synthetic current record and a prior copy."""
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.current = self.root / NAME
        self.current.write_text(RECORD, encoding="utf-8")
        self.prior = self.root / "prior" / NAME
        self.prior.parent.mkdir()
        self.prior.write_text(RECORD, encoding="utf-8")

    def check(self, arguments: list[str]) -> tuple[int, dict]:
        """Run the checker and return its observed status and result."""
        command = [sys.executable, str(CHECK), "--root", str(self.root), "--json"]
        result = subprocess.run(command + arguments, capture_output=True,
                                text=True, check=False, timeout=10)
        return result.returncode, json.loads(result.stdout)

    def test_valid_record(self) -> None:
        """Accept a structurally valid record without asserting closure."""
        code, result = self.check([NAME])
        self.assertEqual(code, 0, result)
        self.assertEqual(result["status"], "CHECKED")

    def test_identity_mismatch(self) -> None:
        """Reject record metadata that disagrees with the filename."""
        self.current.write_text(RECORD.replace("REQ-SEC-0012", "REQ-SEC-0013"),
                                encoding="utf-8")
        self.assertEqual(self.check([NAME])[0], 1)

    def test_invalid_event(self) -> None:
        """Reject a skipped event number and invalid UTC timestamp."""
        text = RECORD.replace("EVT-001", "EVT-003").replace("2026-01-01T00:00:00Z", "unknown")
        self.current.write_text(text, encoding="utf-8")
        code, result = self.check([NAME])
        self.assertEqual(code, 1)
        self.assertEqual(len(result["failures"]), 2)

    def test_append_history(self) -> None:
        """Accept a new event without modifying previous entries."""
        event = RECORD[RECORD.index("### EVT-001"):RECORD.index("## Current disposition")]
        event = event.replace("EVT-001", "EVT-002").replace("REPORTED", "NOTE")
        self.current.write_text(RECORD.replace("## Current disposition", event +
                                              "## Current disposition"), encoding="utf-8")
        self.assertEqual(self.check([NAME, "--previous", f"prior/{NAME}"])[0], 0)

    def test_history_rewritten(self) -> None:
        """Reject a change to an existing history event."""
        self.current.write_text(RECORD.replace("Reproduced synthetic failure.", "Changed."),
                                encoding="utf-8")
        code, result = self.check([NAME, "--previous", f"prior/{NAME}"])
        self.assertEqual(code, 1)
        self.assertIn("prior history was removed or changed", str(result))

    def test_duplicate_id(self) -> None:
        """Reject two selected files with the same permanent identity."""
        self.assertEqual(self.check([NAME, f"prior/{NAME}"])[0], 1)

    def test_outside_path(self) -> None:
        """Reject access beyond the selected root."""
        self.assertEqual(self.check(["../outside.md"])[0], 1)


if __name__ == "__main__":
    unittest.main()
