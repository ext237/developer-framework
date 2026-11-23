"""Protect the editable questionnaire and directory-project evidence support."""
import json
from pathlib import Path
import re
import unittest

try:
    from jsonschema import Draft202012Validator
except ImportError:
    Draft202012Validator = None

ROOT = Path(__file__).resolve().parents[2]
QUESTIONNAIRE = ROOT / 'framework/standards/asdst-project.jsonc'


def parse_template(text):
    """Normalize this template's full-line comments and trailing commas for JSON validation."""
    lines = [line for line in text.splitlines() if not line.lstrip().startswith('//')]
    return json.loads(re.sub(r',\s*([}\]])', r'\1', '\n'.join(lines)))


class SetupQuestionnaire(unittest.TestCase):
    def test_blank_template_is_valid_and_resumable(self):
        data = parse_template(QUESTIONNAIRE.read_text())
        self.assertIsInstance(data['answers'], dict)
        self.assertTrue(data['answers'])
        self.assertEqual('incomplete', data['setup']['status'])
        self.assertTrue(all(s == 'pending' for s in data['setup']['steps'].values()))
        self.assertIsNone(data['setup']['plan_approval'])

    def test_every_commented_choice_can_be_enabled(self):
        text = QUESTIONNAIRE.read_text()
        choices = list(re.finditer(r'(?m)^(\s*)// ("[^"\n]+",)$', text))
        self.assertGreater(len(choices), 20)
        for choice in choices:
            edited = text[:choice.start()] + choice.group(1) + choice.group(2) + text[choice.end():]
            data = parse_template(edited)
            selected = json.loads(choice.group(2)[:-1])
            self.assertTrue(any(selected in q['answer'] for q in data['answers'].values() if isinstance(q['answer'], list)))

    def test_referenced_markdown_files_exist(self):
        for path in (ROOT / 'framework').rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if '://' in link or link.startswith('#'):
                    continue
                self.assertTrue((path.parent / link.split('#')[0]).exists(), f'{path}: {link}')

    @unittest.skipIf(Draft202012Validator is None, "JSON Schema validator unavailable")
    def test_git_and_directory_result_records(self):
        schema = json.loads((ROOT / 'framework/standards/shared/schemas/test-result.schema.json').read_text())
        validator = Draft202012Validator(schema)
        base = dict(qa_case_id='QA-REP-0001', case_revision='1', environment='isolated',
                    runner='test', started_at='2026-11-22T00:00:00Z', outcome='PASS',
                    actual_result='Matched expected result', evidence=['results.txt'])
        validator.validate(dict(base, commit_sha='a' * 40))
        validator.validate(dict(base, snapshot_manifest='manifest.json', snapshot_sha256='b' * 64))
        validator.validate(dict(base, commit_sha='a' * 40, outcome='BLOCKED'))
        self.assertTrue(list(validator.iter_errors(base)))
        self.assertTrue(list(validator.iter_errors(dict(base, snapshot_manifest='manifest.json'))))
        self.assertTrue(list(validator.iter_errors(dict(base, snapshot_manifest='manifest.json', snapshot_sha256='bad'))))

    @unittest.skipIf(Draft202012Validator is None, "JSON Schema validator unavailable")
    def test_version_two_pass_requires_result_and_evidence(self):
        schema = json.loads((ROOT / 'framework/standards/shared/schemas/test-result.schema.json').read_text())
        validator = Draft202012Validator(schema)
        record = dict(schema_version=2, qa_case_id='SEC-REP-0001', case_revision='1',
                      commit_sha='a' * 40, environment='isolated', runner='test',
                      started_at='2026-11-22T00:00:00Z', outcome='PASS',
                      actual_result='Denied access without changing data', evidence=['results.txt'])
        validator.validate(record)
        for changes in ({'actual_result': ''}, {'actual_result': ' \n\t'},
                        {'evidence': []}, {'evidence': ['']}, {'evidence': [' \t']},
                        {'outcome': 'NOT_VERIFIED'}, {'schema_version': 3}):
            with self.subTest(changes=changes):
                self.assertTrue(list(validator.iter_errors(dict(record, **changes))))
        for status in ('FAIL', 'BLOCKED', 'NOT_RUN'):
            validator.validate(dict(record, outcome=status, actual_result='', evidence=[]))

    @unittest.skipIf(Draft202012Validator is None, "JSON Schema validator unavailable")
    def test_legacy_records_retain_their_schema_rules(self):
        schema = json.loads((ROOT / 'framework/standards/shared/schemas/test-result.schema.json').read_text())
        validator = Draft202012Validator(schema)
        record = dict(qa_case_id='QA-REP-0001', case_revision='1', commit_sha='a' * 40,
                      environment='isolated', runner='test', started_at='2026-11-22T00:00:00Z',
                      outcome='PASS', actual_result='', evidence=[])
        validator.validate(record)
        validator.validate(dict(record, schema_version=1))
        for status in ('NOT_VERIFIED', 'NOT_APPLICABLE'):
            validator.validate(dict(record, outcome=status))

    def test_editor_configuration_is_parseable(self):
        import configparser
        config = configparser.ConfigParser(interpolation=None)
        config.read_string('[DEFAULT]\n' + (ROOT / 'framework/config/.editorconfig').read_text())
        self.assertEqual('utf-8', config['*']['charset'])

    def test_minimal_selected_install_executes_without_maintenance(self):
        import shutil
        import subprocess
        import sys
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            project = Path(folder) / 'project'
            target = project / 'standards/shared/tools'
            target.mkdir(parents=True)
            source = ROOT / 'framework/standards/shared/tools'
            for name in ('check_environment.py', 'check_project_layout.py', 'check_documentation.py'):
                shutil.copy2(source / name, target / name)
            (project / 'docs').mkdir()
            (project / 'docs/spec.md').write_text('# Example\n\nDescribe one requirement.\n')
            self.assertFalse((project / 'maintenance').exists())
            result = subprocess.run(
                [sys.executable, str(target / 'check_environment.py'), str(project),
                 '--require-path', 'docs/spec.md', '--check-layout', '--json'],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            result = subprocess.run(
                [sys.executable, str(target / 'check_documentation.py'), str(project / 'docs/spec.md')],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

