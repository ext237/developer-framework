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
                source = (ROOT / 'framework/standards/agents/dev/technologies' / f'{name.lower().replace(chr(95), chr(45))}.md').read_text()
                section = source.split('## Identifier naming and code formatting', 1)
                self.assertEqual(2, len(section))
                rule = section[1].split('## File names and file placement', 1)[0]
                self.assertIn('### Platform and toolchain rules', rule)
                self.assertIn('### Project conventions', rule)
                self.assertIn('### Verification', rule)
                self.assertGreaterEqual(rule.count('\n- '), 5)
                self.assertIn('**Reference:** https://', rule)

    def test_indentation_is_owned_by_each_language(self) -> None:
        editor = (ROOT / 'framework-info/sources/.editorconfig').read_text()
        self.assertNotIn('indent_style', editor)
        self.assertNotIn('indent_size', editor)
        self.assertNotIn('*.{', editor)
        self.assertIn('four spaces', (ROOT / 'framework/standards/agents/dev/technologies/php.md').read_text())
        self.assertIn('four spaces', (ROOT / 'framework/standards/agents/dev/technologies/python.md').read_text())
        self.assertIn('two-space', (ROOT / 'framework/standards/agents/dev/technologies/shell.md').read_text())
        self.assertIn('tab indentation for Makefile', (ROOT / 'framework/standards/agents/dev/technologies/cli.md').read_text())

    def test_shared_editorconfig_contains_only_text_invariants(self) -> None:
        config = configparser.ConfigParser(interpolation=None)
        config.read_string('[DEFAULT]\n' + (ROOT / 'framework-info/sources/.editorconfig').read_text())
        self.assertEqual('utf-8', config['*']['charset'])
        self.assertEqual('lf', config['*']['end_of_line'])
        self.assertEqual('true', config['*']['insert_final_newline'])
        self.assertEqual('true', config['*']['trim_trailing_whitespace'])
        self.assertEqual({'*'}, set(config.sections()))

    def test_formatter_values_are_located_in_selected_technology(self) -> None:
        self.assertFalse((ROOT / '.prettierrc.json').exists())
        source = (ROOT / 'framework/standards/agents/dev/technologies/javascript.md').read_text()
        value = source.split('```json', 1)[1].split('```', 1)[0]
        data = json.loads(value)
        self.assertEqual(False, data['useTabs'])
        self.assertEqual(2, data['tabWidth'])
        self.assertEqual(True, data['semi'])
        self.assertEqual(False, data['singleQuote'])
        self.assertEqual('lf', data['endOfLine'])
        self.assertEqual('all', data['trailingComma'])
        self.assertFalse((ROOT / 'node_modules').exists())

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
                source = (ROOT / 'framework/standards/agents/dev/technologies' / f'{name.lower().replace(chr(95), chr(45))}.md').read_text()
                self.assertIn(expected, source)

    def test_shared_gate_cannot_silently_skip_missing_tools(self) -> None:
        agent = (ROOT / 'framework/standards/agents/dev/implementation.md').read_text()
        gate = (ROOT / 'framework/standards/agents/supervisor/delivery-gates.md').read_text()
        self.assertIn('Stop acceptance if a required native formatting or naming check cannot run', agent)
        self.assertIn('required failed, blocked, or unexecuted check prevents acceptance', gate)
        self.assertIn('Reject unrelated formatting changes', agent)

    def test_no_extra_agent_facing_style_standard(self) -> None:
        self.assertFalse((ROOT / 'docs/standards/FORMATTING.md').exists())
        self.assertFalse((ROOT / 'docs/standards/NAMING.md').exists())
        self.assertFalse((ROOT / 'docs/standards/FILE_ORGANIZATION.md').exists())

    def test_guide_rules_survive_install_without_maintenance_info(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / 'project'
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('__pycache__'))
            shutil.copy2(copy / 'framework-info/sources/.editorconfig', copy / '.editorconfig')
            shutil.rmtree(copy / 'framework-info')
            self.assertTrue((copy / '.editorconfig').exists())
            self.assertFalse((copy / '.prettierrc.json').exists())
            self.assertIn('## Identifier naming and code formatting',
                          (copy / 'framework/standards/agents/dev/technologies/swift.md').read_text())
            self.assertIn('Stable coding style across agent sessions',
                          (copy / 'framework/standards/agents/dev/implementation.md').read_text())


if __name__ == '__main__':
    unittest.main()
