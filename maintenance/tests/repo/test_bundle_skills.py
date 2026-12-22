"""Tests for the chat versions of the skills.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks maintenance/scripts/bundle_skills.py: the files in framework/chat-skills/ are current, the zip file has
the skill folder, the single file has each file of the skill, and each link goes to a heading in the single file.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/repo/test_bundle_skills.py
    Run all the repo tests:  python3 -B -m unittest discover -s maintenance/tests/repo
"""

from __future__ import annotations

import importlib.util
import io
from pathlib import Path
import re
import subprocess
import sys
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "maintenance" / "scripts" / "bundle_skills.py"
SPEC = importlib.util.spec_from_file_location("bundle_skills", SCRIPT)
BUNDLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUNDLE)


class BundleTest(unittest.TestCase):

    def test_dist_files_are_current(self) -> None:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--check"], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_output_is_the_same_each_time(self) -> None:
        self.assertEqual(BUNDLE.outputs(), BUNDLE.outputs())

    def test_zip_entries_have_no_compression(self) -> None:
        for name in BUNDLE.CHAT_SKILLS:
            with zipfile.ZipFile(io.BytesIO(BUNDLE.skill_zip(BUNDLE.SKILLS / name))) as archive:
                self.assertEqual({entry.compress_type for entry in archive.infolist()}, {zipfile.ZIP_STORED})

    def test_zip_has_the_skill_folder(self) -> None:
        for name in BUNDLE.CHAT_SKILLS:
            with zipfile.ZipFile(io.BytesIO(BUNDLE.skill_zip(BUNDLE.SKILLS / name))) as archive:
                names = archive.namelist()
            self.assertEqual(names[0], f"{name}/SKILL.md")
            expected = {f"{name}/{path.relative_to(BUNDLE.SKILLS / name).as_posix()}" for path in BUNDLE.skill_files(BUNDLE.SKILLS / name)}
            self.assertEqual(set(names), expected)

    def test_single_file_has_each_file_and_front_matter_first(self) -> None:
        for name in BUNDLE.CHAT_SKILLS:
            folder = BUNDLE.SKILLS / name
            text = BUNDLE.skill_markdown(folder)
            self.assertTrue(text.startswith(f"---\nname: {name}\n"))
            for path in BUNDLE.skill_files(folder)[1:]:
                if path.suffix == ".md":
                    self.assertIn(f"# File: {path.relative_to(folder).as_posix()}\n", text)

    def test_each_link_goes_to_a_heading(self) -> None:
        for name in BUNDLE.CHAT_SKILLS:
            text = BUNDLE.skill_markdown(BUNDLE.SKILLS / name)
            headings = {BUNDLE.anchor(match) for match in re.findall(r"^# File: (\S+)$", text, re.M)}
            self.assertNotRegex(text, r"\]\([^)#:\s]+\.md\)")
            for target in re.findall(r"\]\(#([^)]+)\)", text):
                self.assertIn(target, headings)


if __name__ == "__main__":
    unittest.main()
