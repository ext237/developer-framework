"""Check that desktop, mobile, and shell instructions are complete and selected."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDES = (
    "swift.md", "swiftui.md", "ios.md", "macos.md",
    "csharp-dotnet.md", "windows.md", "shell.md", "powershell.md",
)
STRUCTURE = ROOT / "framework" / "standards" / "shared" / "tools" / "check_code_structure.py"


class PlatformGuideTests(unittest.TestCase):
    """Check source boundaries and deliberately unsupported structural checks."""

    def test_guide_content_and_index(self) -> None:
        """Keep specific security, QA, and performance guidance in each guide."""
        index = (ROOT / "framework/standards/agents/dev/technologies/README.md").read_text(encoding="utf-8")
        for filename in GUIDES:
            with self.subTest(guide=filename):
                guide = (ROOT / "framework/standards/agents/dev/technologies" / filename).read_text(encoding="utf-8")
                self.assertIn('Select retained guides', index)
                self.assertNotIn(f"`{filename}`", index)
                self.assertGreaterEqual(len(guide.splitlines()), 55)
                self.assertRegex(guide.lower(), r"(?m)^## .*?(?:test|review).*?$")
                self.assertIn("performance impact assessment", guide.lower())
                self.assertTrue(any(term in guide.lower() for term in ("authorize", "authorization", "permission")))
                self.assertTrue(any(term in guide.lower() for term in ("approval", "approved")))
                self.assertNotIn("profile-catalog", guide)
                self.assertNotIn("maintenance", guide)

    def test_agent_instruction_selection(self) -> None:
        """Require task-specific Apple, Windows, and shell guide selection."""
        agents = (ROOT / "framework/standards/agents/dev/implementation.md").read_text(encoding="utf-8")
        self.assertIn("Read every retained technology guide", agents)
        self.assertIn("Do not load guides for technologies", agents)
        for name in ("swift.md", "ios.md", "macos.md", "windows.md", "shell.md", "powershell.md"):
            self.assertNotIn(name, agents)

    def test_unsupported_languages_do_not_pass(self) -> None:
        """Treat unconfigured native analyzers as NOT VERIFIED."""
        fixtures = {
            "sample.swift": "func run() {}\n",
            "sample.cs": "class Example {}\n",
            "sample.ps1": "Write-Output 'ok'\n",
            "sample.sh": "#!/bin/sh\nprintf 'ok\\n'\n",
            "sample.xaml": "<Grid />\n",
            "sample.storyboard": "<document />\n",
            "sample.csproj": "<Project />\n",
        }
        with tempfile.TemporaryDirectory() as folder:
            for name, content in fixtures.items():
                path = Path(folder) / name
                path.write_text(content, encoding="utf-8")
                proc = subprocess.run(
                    [sys.executable, str(STRUCTURE), str(path)],
                    check=False, text=True, capture_output=True,
                )
                with self.subTest(source=name):
                    self.assertEqual(proc.returncode, 2)
                    self.assertIn("NOT VERIFIED", proc.stdout)
                    self.assertIn("MANUAL REVIEW REQUIRED", proc.stdout)


if __name__ == "__main__":
    unittest.main()
