"""Test repository documentation verification with disposable fixtures."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "framework/standards/shared"
CHECK = SHARED / "tools/check_repository_documentation.py"
PLAN = SHARED / "templates/repository-documentation-plan.json"


class RepositoryDocumentationTests(unittest.TestCase):
    """Verify success, exclusions, inventory errors, and path restrictions."""

    def setUp(self) -> None:
        """Create a synthetic repository and a matching resolved inventory."""
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.plan = json.loads(PLAN.read_text(encoding="utf-8"))
        for entry in self.plan["documents"].values():
            path = self.root / entry["path"]
            path.parent.mkdir(parents=True, exist_ok=True)
            content = "# Fixture\n\n" + "\n\n".join(
                f"## {section}\n\nFixture content." for section in entry["sections"]
            )
            path.write_text(content, encoding="utf-8")
        self.register = self.root / "DEPENDENCY_REGISTER.md"
        self.register.write_text(
            "## Inventory\n\n| Name | Resolved version | License | Notice obligations |\n"
            "| --- | --- | --- | --- |\n| example | 1.2.3 | MIT | Notice required |\n\n"
            "## External prerequisites\n\nNone.\n", encoding="utf-8",
        )
        self.notices = self.root / "THIRD_PARTY_NOTICES.md"
        self.notices.write_text(
            "## Notices\n\n| Name | Resolved version |\n| --- | --- |\n"
            "| example | 1.2.3 |\n\n## Generation and review\n\nFixture evidence.\n",
            encoding="utf-8",
        )
        source = self.root / "example.lock"
        source.write_text("example 1.2.3\n", encoding="utf-8")
        self.plan["dependency_sources"] = ["example.lock"]
        self.plan["inventory"] = "inventory.json"
        self.inventory = {
            "sources": {"example.lock": hashlib.sha256(source.read_bytes()).hexdigest()},
            "components": [{"name": "example", "version": "1.2.3", "direct": True,
                            "license": "MIT", "notice_required": True}],
        }

    def check(self) -> tuple[int, dict]:
        """Run the committed checker and return its actual result."""
        for name, data in (("plan.json", self.plan), ("inventory.json", self.inventory)):
            (self.root / name).write_text(json.dumps(data), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(CHECK), "--root", str(self.root), "--plan",
             "plan.json", "--json"],
            capture_output=True, text=True, check=False, timeout=10,
        )
        return result.returncode, json.loads(result.stdout)

    def test_complete_fixture(self) -> None:
        """Accept the measured checks without claiming legal compliance."""
        code, record = self.check()
        self.assertEqual(code, 0, record)
        self.assertEqual(record["status"], "CHECKED")

    def test_api_guide_applicability(self) -> None:
        """Require the API guide only when the approved plan selects it."""
        (self.root / "docs/api/README.md").unlink()
        code, record = self.check()
        self.assertEqual(code, 1)
        self.assertIn("README.md", " ".join(record["failures"]))
        self.plan["documents"]["api_guide"] = {
            "applicable": False, "reason": "No provided or consumed APIs."
        }
        self.assertEqual(self.check()[0], 0)

    def test_missing_document(self) -> None:
        """Reject a required document that does not exist."""
        (self.root / "INSTALL.md").unlink()
        code, record = self.check()
        self.assertEqual(code, 1)
        self.assertIn("INSTALL.md", " ".join(record["failures"]))

    def test_exclusions(self) -> None:
        """Allow a documented optional exclusion, not a mandatory exclusion."""
        self.plan["documents"]["administration"] = {
            "applicable": False, "reason": "No administrative duties."
        }
        self.assertEqual(self.check()[0], 0)
        self.plan["documents"]["readme"] = {"applicable": False, "reason": "Example"}
        self.assertEqual(self.check()[0], 1)

    def test_heading_and_link(self) -> None:
        """Reject missing headings and broken links, but ignore fenced examples."""
        path = self.root / "README.md"
        path.write_text("# Fixture\n\n[Missing](absent.md)\n", encoding="utf-8")
        code, record = self.check()
        self.assertEqual(code, 1)
        self.assertIn("missing heading", " ".join(record["failures"]))
        self.assertIn("broken link", " ".join(record["failures"]))

    def test_stale_version_and_source(self) -> None:
        """Reject stale inventory evidence and unmatched resolved versions."""
        (self.root / "example.lock").write_text("example 2.0.0", encoding="utf-8")
        self.inventory["components"][0]["version"] = "2.0.0"
        code, record = self.check()
        self.assertEqual(code, 1)
        findings = " ".join(record["failures"])
        self.assertIn("Stale inventory source", findings)
        self.assertIn("Missing dependency or version", findings)

    def test_missing_notice_and_license(self) -> None:
        """Reject a missing notice and distinguish an unresolved license."""
        self.notices.write_text("## Notices\n\n## Generation and review\n", encoding="utf-8")
        self.inventory["components"][0]["license"] = None
        code, record = self.check()
        self.assertEqual(code, 1)
        self.assertIn("Missing required notice", " ".join(record["failures"]))
        self.assertIn("License not verified", " ".join(record["not_verified"]))

    def test_missing_inventory(self) -> None:
        """Do not report a successful gate when inventory evidence is absent."""
        self.plan["inventory"] = None
        code, record = self.check()
        self.assertEqual(code, 2)
        self.assertEqual(record["status"], "NOT_VERIFIED")

    def test_path_escape(self) -> None:
        """Reject a plan path outside the approved project root."""
        self.plan["documents"]["readme"]["path"] = "../README.md"
        code, record = self.check()
        self.assertEqual(code, 1)
        self.assertIn("Path leaves the project root", " ".join(record["failures"]))


if __name__ == "__main__":
    unittest.main()
