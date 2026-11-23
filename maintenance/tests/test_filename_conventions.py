"""Check required and optional filename rules in the technology guides."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDE_DIR = ROOT / 'framework/standards/agents/dev/technologies'
NAMES = (
    'API', 'CLI', 'CSHARP_DOTNET', 'CSS', 'HTML', 'IOS',
    'JAVASCRIPT', 'LARAVEL', 'MACOS', 'PHP', 'POWERSHELL',
    'PYTHON', 'REACT', 'SHELL', 'SQL', 'SWIFT', 'SWIFTUI',
    'TYPESCRIPT', 'WINDOWS',
)


class FilenamePlacementRules(unittest.TestCase):
    def test_every_technology_has_both_rule_types(self) -> None:
        for name in NAMES:
            with self.subTest(technology=name):
                source = (GUIDE_DIR / f'{name.lower().replace(chr(95), chr(45))}.md').read_text()
                self.assertIn('## File names and file placement', source)
                head, rest = source.split('### Platform and toolchain rules', 1)
                tool_rules, conventions = rest.split('### Project conventions', 1)
                self.assertGreaterEqual(tool_rules.count('\n- '), 2)
                self.assertGreaterEqual(conventions.count('\n- '), 5)
                self.assertNotIn('FILE_ORGANIZATION.md', source)

    def test_native_names_are_explicit(self) -> None:
        examples = {
            'PHP': 'PSR-4',
            'LARAVEL': 'YYYY_MM_DD_HHMMSS_create_orders_table.php',
            'PYTHON': 'pyproject.toml',
            'SWIFT': 'Package.swift',
            'POWERSHELL': '<ModuleName>.psm1',
            'WINDOWS': 'App.xaml.cs',
            'TYPESCRIPT': 'tsconfig.json',
            'REACT': 'Next.js App Router',
        }
        for name, example in examples.items():
            with self.subTest(technology=name):
                self.assertIn(example, (GUIDE_DIR / f'{name.lower().replace(chr(95), chr(45))}.md').read_text())

    def test_optional_patterns_are_not_misrepresented(self) -> None:
        self.assertIn('React itself does not require',
                      (GUIDE_DIR / 'react.md').read_text())
        self.assertIn('For installable packages, prefer',
                      (GUIDE_DIR / 'python.md').read_text())
        self.assertIn('a module manifest',
                      (GUIDE_DIR / 'powershell.md').read_text())
        self.assertIn('The selected migration runner controls',
                      (GUIDE_DIR / 'sql.md').read_text())

    def test_shared_placement_and_review_are_explicit(self) -> None:
        coding = (ROOT / 'framework/standards/agents/dev/coding.md').read_text()
        agent = (ROOT / 'framework/standards/agents/dev/implementation.md').read_text()
        gates = (ROOT / 'framework/standards/agents/supervisor/delivery-gates.md').read_text()
        self.assertIn('**Platform and toolchain rules:**', coding)
        self.assertIn('**Project conventions:**', coding)
        self.assertIn('required toolchain filenames', agent)
        self.assertIn('project naming conventions', gates)

    def test_temporary_names_require_review(self) -> None:
        import importlib.util
        import tempfile

        source = ROOT / 'framework/standards/shared/tools/check_project_layout.py'
        spec = importlib.util.spec_from_file_location('layout_checker_rules', source)
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'order-service-new.ts').write_text('// sample')
            (root / 'OrderSummary.tsx').write_text('// sample')
            (root / 'New-Item.ps1').write_text('# sample')
            failures, findings, _ = module.scan(root)
            self.assertEqual([], failures)
            self.assertEqual(1, len(findings))
            self.assertIn('order-service-new.ts', findings[0])

    def test_no_separate_file_organization_document(self) -> None:
        self.assertFalse((ROOT / 'docs/standards/FILE_ORGANIZATION.md').exists())
        for path in [ROOT / 'README.md', ROOT / 'AGENTS.md']:
            self.assertNotIn('FILE_ORGANIZATION.md', path.read_text())


if __name__ == '__main__':
    unittest.main()
