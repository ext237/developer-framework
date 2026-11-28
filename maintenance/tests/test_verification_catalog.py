"""Test rule catalog validation with isolated synthetic sources."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CHECKER = (Path(__file__).resolve().parents[2] /
           "framework/standards/shared/tools/check_verification_catalog.py")


class VerificationCatalogTests(unittest.TestCase):
    """Check catalog integrity without asserting application compliance."""

    def setUp(self) -> None:
        """Prepare a disposable source, tool and one mapped rule."""
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "rule.md").write_text("Keep input bounded.\n", encoding="utf-8")
        (self.root / "tool.py").write_text(
            "raise RuntimeError('Do not execute catalog tools')\n", encoding="utf-8"
        )
        self.rule = {
            "id": "TEST-001", "source": "rule.md", "anchor": "Keep input bounded.",
            "verification": "partial", "implementation": "existing",
            "severity": "blocking", "method": "Measure size.",
            "limitations": "Review the configured bound.", "tool": "tool.py",
            "status": "active",
        }
        self.catalog = {
            "schema_version": 1,
            "sources": [{"path": "rule.md", "coverage": "partial"}],
            "rules": [self.rule],
        }

    def check(self) -> tuple[int, dict]:
        """Execute the checker with the current synthetic catalog."""
        (self.root / "catalog.json").write_text(
            json.dumps(self.catalog), encoding="utf-8"
        )
        result = subprocess.run(
            [sys.executable, str(CHECKER), "--root", str(self.root),
             "--catalog", "catalog.json", "--json"],
            capture_output=True, text=True, check=False, timeout=10,
        )
        return result.returncode, json.loads(result.stdout)

    def test_valid_partial_catalog(self) -> None:
        """Accept a consistent mapping without executing its referenced tool."""
        code, result = self.check()
        self.assertEqual(code, 0, result)
        self.assertEqual(result["status"], "CHECKED")
        self.assertEqual(result["incomplete_sources"], ["rule.md"])

    def test_duplicate_identity(self) -> None:
        """Reject duplicate permanent rule identifiers."""
        self.catalog["rules"].append(dict(self.rule))
        code, result = self.check()
        self.assertEqual(code, 1)
        self.assertIn("Duplicate rule ID", " ".join(result["failures"]))

    def test_changed_source(self) -> None:
        """Reject a mapping after its source anchor disappears."""
        (self.root / "rule.md").write_text("Different requirement.", encoding="utf-8")
        code, result = self.check()
        self.assertEqual(code, 1)
        self.assertIn("source text changed", " ".join(result["failures"]))

    def test_missing_tool(self) -> None:
        """Reject an existing implementation with no accessible tool."""
        (self.root / "tool.py").unlink()
        self.assertEqual(self.check()[0], 1)

    def test_planned_check(self) -> None:
        """Retain a planned check without requiring a nonexistent tool."""
        self.rule.update(implementation="planned", tool=None)
        code, result = self.check()
        self.assertEqual(code, 0, result)
        self.assertEqual(result["implementation_counts"], {"planned": 1})

    def test_pending_coverage(self) -> None:
        """Reject inconsistent coverage labels and retain unmapped sources."""
        self.catalog["sources"][0]["coverage"] = "pending"
        self.assertEqual(self.check()[0], 1)
        self.catalog["rules"] = []
        code, result = self.check()
        self.assertEqual(code, 0, result)
        self.assertEqual(result["source_counts"], {"pending": 1})

    def test_outside_path(self) -> None:
        """Reject a referenced file outside the approved root."""
        self.rule["tool"] = "../outside.py"
        code, result = self.check()
        self.assertEqual(code, 1)
        self.assertIn("Path leaves", " ".join(result["failures"]))

    def test_retired_identifier(self) -> None:
        """Reserve retired IDs without requiring their old source or tool."""
        self.catalog["rules"].append({
            "id": "TEST-002", "status": "retired",
            "retirement_reason": "Replaced obsolete requirement.",
            "replaced_by": "TEST-001",
        })
        self.assertEqual(self.check()[0], 0)
        self.catalog["rules"][-1]["replaced_by"] = "TEST-999"
        self.assertEqual(self.check()[0], 1)


if __name__ == "__main__":
    unittest.main()
