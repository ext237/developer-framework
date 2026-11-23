"""Exercise the generic project layout checker with disposable directories."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

CHECKER = Path(__file__).resolve().parents[2] / 'framework' / 'standards' / 'shared' / 'tools' / 'check_project_layout.py'
SPEC = importlib.util.spec_from_file_location('check_project_layout', CHECKER)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class LayoutChecks(unittest.TestCase):
    def test_normal_web_assets_pass(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / 'public' / 'assets' / 'images'
            path.mkdir(parents=True)
            (path / 'logo.svg').write_text('safe')
            errors, warnings, count = MODULE.scan(root)
            self.assertEqual([], errors)
            self.assertEqual([], warnings)
            self.assertGreater(count, 0)

    def test_two_image_folders_require_review(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'public' / 'img').mkdir(parents=True)
            (root / 'public' / 'images').mkdir()
            errors, warnings, _ = MODULE.scan(root)
            self.assertEqual([], errors)
            self.assertTrue(any('duplicate directory roles' in finding for finding in warnings))

    def test_case_collision_fails(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'Logo.svg').write_text('one')
            (root / 'logo.svg').write_text('two')
            errors, _, _ = MODULE.scan(root)
            self.assertTrue(any('Case collision' in error for error in errors))

    def test_mixed_native_sources_need_review_not_failure(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'Sources' / 'NativeModule').mkdir(parents=True)
            (root / 'src' / 'web').mkdir(parents=True)
            errors, warnings, _ = MODULE.scan(root)
            self.assertEqual([], errors)
            self.assertTrue(any('overlapping directory roles' in w for w in warnings))

    def test_runtime_logs_fail(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'runtime.log').write_text('private')
            errors, _, _ = MODULE.scan(root)
            self.assertTrue(any('Runtime log' in error for error in errors))

    def test_maintenance_named_directory_is_not_hidden(self) -> None:
        """A generic checker must not skip user source named maintenance."""
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            folder_path = root / 'maintenance'
            folder_path.mkdir()
            (folder_path / 'runtime.log').write_text('private')
            errors, _, _ = MODULE.scan(root)
            self.assertTrue(any('Runtime log' in error for error in errors))

    def test_test_fixture_log_does_not_fail(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / 'tests' / 'fixtures'
            path.mkdir(parents=True)
            (path / 'expected.log').write_text('synthetic')
            errors, _, _ = MODULE.scan(root)
            self.assertEqual([], errors)

    def test_xcode_asset_catalog_does_not_trigger_alias(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'Application' / 'Assets.xcassets').mkdir(parents=True)
            (root / 'Application' / 'Features').mkdir()
            errors, _, _ = MODULE.scan(root)
            self.assertEqual([], errors)

    def test_competing_asset_owners_require_review(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'public' / 'assets').mkdir(parents=True)
            (root / 'public' / 'images').mkdir()
            errors, warnings, _ = MODULE.scan(root)
            self.assertEqual([], errors)
            self.assertTrue(any('asset owners' in warning for warning in warnings))

    def test_file_placement_rules_have_single_owner(self) -> None:
        root = Path(__file__).resolve().parents[2]
        self.assertFalse((root / 'docs/standards/FILE_ORGANIZATION.md').exists())
        coding = (root / 'framework/standards/agents/dev/coding.md').read_text()
        self.assertIn('## File ownership, naming, and placement', coding)
        for path in root.rglob('*.md'):
            self.assertNotIn('FILE_ORGANIZATION.md', path.read_text(), str(path))
        technology_guides = [
            path for path in (root / 'framework/standards/agents/dev/technologies').glob('*.md')
            if path.name != 'README.md'
        ]
        self.assertEqual(19, len(technology_guides))
        for path in technology_guides:
            self.assertIn('## File names and file placement', path.read_text())
            self.assertIn('### Platform and toolchain rules', path.read_text())
            self.assertIn('### Project conventions', path.read_text())

    def test_untracked_env_requires_review(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / '.env').write_text('NOT_A_REAL_SECRET=sample')
            errors, warnings, _ = MODULE.scan(root)
            self.assertEqual([], errors)
            self.assertTrue(any('local credentials file' in note for note in warnings))


if __name__ == '__main__':
    unittest.main()
