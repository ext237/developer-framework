"""Reject technology-specific rules outside their owning guides."""

from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDES = ROOT / 'framework/standards/agents/dev/technologies'
STANDARDS = ROOT / 'framework/standards'


class TechnologySeparationTests(unittest.TestCase):
    def test_common_editor_and_git_config_are_technology_neutral(self) -> None:
        editor = (ROOT / 'framework-info/sources/.editorconfig').read_text()
        attributes = (ROOT / 'framework-info/sources/.gitattributes').read_text()
        ignores = (ROOT / '.gitignore').read_text()
        for item in ('indent_size', 'indent_style', '*.php', '*.py', '*.sh', '*.js'):
            self.assertNotIn(item, editor)
        self.assertNotIn('*.sh', attributes)
        self.assertNotIn('*.py', attributes)
        for item in ('node_modules/', 'vendor/', '__pycache__/', '.venv/', 'htmlcov/'):
            self.assertNotIn(item, ignores)
        self.assertFalse((ROOT / '.prettierrc.json').exists())

    def test_native_manifest_and_log_paths_live_in_selected_guides(self) -> None:
        log = (STANDARDS / 'agents/dev/logging.md').read_text()
        dependencies = (STANDARDS / 'shared/dependencies.md').read_text()
        for term in ('PSR-3', 'Laravel', 'storage/logs/', 'XDG', 'Apple', 'Windows'):
            self.assertNotIn(term, log)
        for term in ('composer.json', 'package.json', 'pyproject.toml'):
            self.assertNotIn(term, dependencies)
        self.assertIn('PSR-3', (GUIDES / 'php.md').read_text())
        self.assertIn('storage/logs/', (GUIDES / 'laravel.md').read_text())
        self.assertIn('composer.json', (GUIDES / 'php.md').read_text())
        self.assertIn('pyproject.toml', (GUIDES / 'python.md').read_text())
        self.assertIn('package.json', (GUIDES / 'javascript.md').read_text())

    def test_web_performance_targets_live_in_html_guide(self) -> None:
        shared = (STANDARDS / 'shared/performance.md').read_text()
        html = (GUIDES / 'html.md').read_text()
        for term in ('LCP', 'INP', 'CLS', 'preload', 'prefetch', 'font-display'):
            self.assertNotIn(term, shared)
        for term in ('2.5 seconds', '200 milliseconds', '0.1', 'preload', 'prefetch'):
            self.assertIn(term.lower(), html.lower())

    def test_generic_standards_do_not_contain_native_formatting_specs(self) -> None:
        text = '\n'.join(p.read_text() for p in STANDARDS.rglob('*.md') if 'technologies' not in p.parts)
        for term in ('indent_size =', '.prettierrc.json', 'Package.swift', 'App.xaml',
                     'storage/logs/', 'composer.json', 'pyproject.toml',
                     '`node_modules/`', 'Use PSR-3 levels'):
            self.assertNotIn(term, text)
        for term in ('SwiftUI |', 'PowerShell |', 'WinUI |'):
            self.assertNotIn(term, (STANDARDS / 'shared/technical-terms.md').read_text())

    def test_agent_and_index_do_not_name_technology_files(self) -> None:
        agents = (ROOT / 'framework/standards/agents/dev/implementation.md').read_text()
        index = (GUIDES / 'README.md').read_text()
        for guide in GUIDES.glob('*.md'):
            if guide.name == 'README.md':
                continue
            self.assertNotIn(guide.name, agents)
            self.assertNotIn('`' + guide.name + '`', index)

    def test_install_can_remove_unused_technology_guides(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            project = Path(folder) / 'project'
            shutil.copytree(ROOT, project, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
            shutil.rmtree(project / 'framework-info')
            for path in (project / 'framework/standards/agents/dev/technologies').glob('*.md'):
                if path.name not in ('python.md', 'README.md'):
                    path.unlink()
            self.assertFalse((project / '.prettierrc.json').exists())
            self.assertIn('four spaces', (project / 'framework/standards/agents/dev/technologies/python.md').read_text())
            self.assertIn('Use only the technology guides present',
                          (project / 'framework/standards/agents/dev/technologies/README.md').read_text())
            for path in (project / 'framework/standards').rglob('*.md'):
                text = path.read_text()
                for removed in ('javascript.md', 'swift.md', 'laravel.md', 'css.md'):
                    self.assertNotIn('framework/standards/agents/dev/technologies/' + removed, text)


if __name__ == '__main__':
    unittest.main()
