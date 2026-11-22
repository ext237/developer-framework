"""Verify per-language naming rules and session-stable formatting policy."""

from __future__ import annotations

import configparser
import json
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NAMES = (
    'API', 'CLI', 'CSHARP_DOTNET', 'CSS', 'HTML', 'IOS',
    'JAVASCRIPT', 'LARAVEL', 'MACOS', 'PHP', 'POWERSHELL',
    'PYTHON', 'REACT', 'SHELL', 'SQL', 'SWIFT', 'SWIFTUI',
    'TYPESCRIPT', 'WINDOWS',
)


class CodingStyleRules(unittest.TestCase):
    def test_all_technology_guides_define_native_and_selected_names(self) -> None:
        for name in NAMES:
            with self.subTest(name=name):
                source = (ROOT / 'docs/technologies' / f'{name}.md').read_text()
                section = source.split('## Identifier naming and code formatting', 1)
                self.assertEqual(2, len(section))
                rule = section[1].split('## File names and file placement', 1)[0]
                self.assertIn('### Platform and toolchain rules', rule)
                self.assertIn('### Project conventions', rule)
                self.assertIn('### Verification', rule)
                self.assertGreaterEqual(rule.count('\n- '), 5)
                self.assertIn('**Reference:** https://', rule)

    def test_indentation_is_not_assumed_identical(self) -> None:
        source = (ROOT / '.editorconfig').read_text()
        for expected in ('[*.{php,py,cs,csx,swift,ps1,psm1,psd1,xaml}]',
                         '[*.{sh,bash,zsh,sql}]', '[*.blade.php]',
                         '[Makefile]', 'indent_style = tab'):
            self.assertIn(expected, source)
        self.assertIn('four spaces', (ROOT / 'docs/technologies/PHP.md').read_text())
        self.assertIn('four spaces', (ROOT / 'docs/technologies/PYTHON.md').read_text())
        self.assertIn('two-space', (ROOT / 'docs/technologies/SHELL.md').read_text())

    def test_template_editorconfig_sections_parse(self) -> None:
        config = configparser.ConfigParser(interpolation=None)
        config.read_string('[DEFAULT]\n' + (ROOT / '.editorconfig').read_text())
        self.assertEqual('space', config['*']['indent_style'])
        self.assertEqual('4', config['*.{php,py,cs,csx,swift,ps1,psm1,psd1,xaml}']['indent_size'])
        self.assertEqual('2', config['*.{sh,bash,zsh,sql}']['indent_size'])
        self.assertEqual('2', config['*.blade.php']['indent_size'])
        self.assertEqual('tab', config['Makefile']['indent_style'])

    def test_prettier_is_deterministic_without_dependency_install(self) -> None:
        data = json.loads((ROOT / '.prettierrc.json').read_text())
        self.assertEqual(False, data['useTabs'])
        self.assertEqual(2, data['tabWidth'])
        self.assertEqual(True, data['semi'])
        self.assertEqual(False, data['singleQuote'])
        self.assertEqual('lf', data['endOfLine'])
        self.assertEqual('all', data['trailingComma'])
        self.assertFalse((ROOT / 'node_modules').exists())
        self.assertIn('.prettierrc.json', (ROOT / 'framework-info/README.md').read_text())

    def test_language_contracts_remain_distinct(self) -> None:
        samples = {
            'PHP': 'PSR-4', 'PYTHON': 'snake_case',
            'CSHARP_DOTNET': '_camelCase', 'SWIFT': 'lowerCamelCase',
            'POWERSHELL': 'Verb-Noun', 'REACT': 'Rules of Hooks',
            'SQL': 'lowercase_snake_case', 'CSS': 'kebab-case',
            'API': 'operationId', 'WINDOWS': 'x:Class',
        }
        for name, expected in samples.items():
            with self.subTest(name=name):
                source = (ROOT / 'docs/technologies' / f'{name}.md').read_text()
                self.assertIn(expected, source)

    def test_shared_gate_cannot_silently_skip_missing_tools(self) -> None:
        agent = (ROOT / 'AGENTS.md').read_text()
        gate = (ROOT / 'docs/agents/DELIVERY_GATES.md').read_text()
        self.assertIn('Stop acceptance if a required native formatting or naming check cannot run', agent)
        self.assertIn('Block acceptance when a mandatory formatter or linter is unavailable', gate)
        self.assertIn('Reject unrelated formatting changes', gate)

    def test_no_extra_agent_facing_style_standard(self) -> None:
        self.assertFalse((ROOT / 'docs/standards/FORMATTING.md').exists())
        self.assertFalse((ROOT / 'docs/standards/NAMING.md').exists())
        self.assertFalse((ROOT / 'docs/standards/FILE_ORGANIZATION.md').exists())

    def test_guide_rules_survive_install_without_maintenance_info(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / 'project'
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('__pycache__'))
            shutil.rmtree(copy / 'framework-info')
            self.assertTrue((copy / '.editorconfig').exists())
            self.assertTrue((copy / '.prettierrc.json').exists())
            self.assertIn('## Identifier naming and code formatting',
                          (copy / 'docs/technologies/SWIFT.md').read_text())
            self.assertIn('Stable coding style across agent sessions',
                          (copy / 'AGENTS.md').read_text())


if __name__ == '__main__':
    unittest.main()
