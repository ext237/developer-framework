"""Test required skill routing, manifests, and writing profiles."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "framework/standards/shared"
SKILLS = ROOT / "framework/skills"
CATALOG = SHARED / "skill-catalog.json"
CHECK = SHARED / "tools/check_skills.py"
DOC = SHARED / "tools/check_documentation.py"


class SkillRoutingTests(unittest.TestCase):
    """Verify the source catalog and deliberate failure paths."""

    def check(self, *args, root=SKILLS):
        result = subprocess.run(
            [sys.executable, str(CHECK), "--catalog", str(CATALOG),
             "--skill-root", str(root), "--json", *args],
            capture_output=True, text=True, check=False,
        )
        return result.returncode, json.loads(result.stdout)

    def test_source_catalog(self):
        code, record = self.check("--all")
        self.assertEqual(code, 0, record)
        self.assertEqual(len(record["required"]), 12)
        self.assertEqual(record["required"], record["selected"])

    def test_combined_assignment(self):
        code, record = self.check(
            "--assignment", "task-decomposition", "--assignment", "qa-authoring",
            "--skill", "asd-ste100", "--skill", "task-decomposition",
            "--skill", "qa-verification",
        )
        self.assertEqual(code, 0, record)
        self.assertEqual(record["required"], record["selected"])

    def test_missing_required_selection(self):
        code, record = self.check(
            "--assignment", "task-decomposition", "--skill", "task-decomposition",
        )
        self.assertEqual(code, 1)
        self.assertIn("asd-ste100", " ".join(record["errors"]))

    def test_general_work_does_not_require_ste(self):
        code, record = self.check(
            "--assignment", "implementation", "--skill", "environment-preflight",
        )
        self.assertEqual(code, 0, record)
        self.assertNotIn("asd-ste100", record["required"])

    def test_unknown_assignment(self):
        code, record = self.check("--assignment", "unknown")
        self.assertEqual(code, 1)
        self.assertTrue(record["errors"])

    def test_missing_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            code, record = self.check(
                "--assignment", "implementation", "--skill", "environment-preflight",
                root=Path(directory),
            )
        self.assertEqual(code, 1)
        self.assertIn("Missing skill", " ".join(record["errors"]))

    def test_invalid_manifest_name(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / "environment-preflight"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\nname: incorrect\ndescription: Example skill.\n---\nInstructions.\n",
                encoding="utf-8",
            )
            code, record = self.check(
                "--assignment", "implementation", "--skill", "environment-preflight",
                root=root,
            )
        self.assertEqual(code, 1)
        self.assertIn("name mismatch", " ".join(record["errors"]))

    def test_writing_profiles(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example.md"
            words = " ".join(["Verify"] + ["the"] * 22 + ["result."])
            path.write_text(f"# Example\n\n1. {words}\n", encoding="utf-8")
            for profile, expected in (("general", 0), ("controlled", 1)):
                with self.subTest(profile=profile):
                    result = subprocess.run(
                        [sys.executable, str(DOC), "--profile", profile,
                         str(path), "--json"], capture_output=True, text=True, check=False,
                    )
                    self.assertEqual(result.returncode, expected, result.stdout)
            path.write_text("# Example\n\nAn em " + chr(0x2014) + " dash.\n", encoding="utf-8")
            for profile in ("general", "controlled"):
                with self.subTest(profile=profile):
                    result = subprocess.run(
                        [sys.executable, str(DOC), "--profile", profile,
                         str(path), "--json"], capture_output=True, text=True, check=False,
                    )
                    self.assertEqual(result.returncode, 1, result.stdout)


if __name__ == "__main__":
    unittest.main()
