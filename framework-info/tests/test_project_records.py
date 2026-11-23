"""Verify project map, dependency register, and required lint gates."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


def read(path: str) -> str:
    """Read an owned policy document."""
    return (ROOT / path).read_text(encoding='utf-8')


class ProjectRecords(unittest.TestCase):
    def test_map_created_at_setup(self):
        self.assertIn('creates root `PROJECT_MAP.md`', read('framework/standards/agents/supervisor/ROLES.md'))
        self.assertIn('create `PROJECT_MAP.md`', read('framework-info/README.md'))

    def test_agent_can_update_map_after_task(self):
        role = read('framework/standards/agents/supervisor/ROLES.md')
        self.assertIn('implementer reads the map', role)
        self.assertIn('update it after completing work', role)
        self.assertIn('same feature branch', read('framework/standards/agents/dev/implementation.md'))
        self.assertIn('An unrelated PR does not require a map rewrite', role)

    def test_orchestrator_checks_map_after_ci(self):
        role = read('framework/standards/agents/supervisor/ROLES.md')
        self.assertIn('After required CI and QA pass', role)
        self.assertIn('request a correction', role)
        self.assertIn('Rerun checks against the corrected commit', role)
        self.assertIn('an authorized human performs this final verification', role)

    def test_restrictions_cannot_be_self_granted(self):
        role = read('framework/standards/agents/supervisor/ROLES.md')
        self.assertIn('A restriction change requires prior human authorization', role)
        self.assertIn('not an access-control system', role)
        self.assertIn('restricted paths', read('framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md'))

    def test_register_fields_and_maintenance(self):
        dep = read('docs/standards/DEPENDENCIES.md')
        for term in ('DEPENDENCY_REGISTER.md', 'Resolved version', 'Why needed',
                     'Official upstream URL', 'Last security review (UTC)',
                     'Result and evidence', 'same feature PR', 'lockfiles'):
            with self.subTest(field=term):
                self.assertIn(term, dep)

    def test_register_distinguishes_direct_and_transitive(self):
        dep = read('docs/standards/DEPENDENCIES.md')
        self.assertIn('direct third-party', dep)
        self.assertIn('machine-readable SBOM', dep)
        self.assertIn('transitive', dep)
        self.assertIn('virus-free', dep)

    def test_lint_is_independent_required_status(self):
        ci = read('framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md')
        pr = read('.github/PULL_REQUEST_TEMPLATE.md')
        self.assertIn('| `ci/lint` |', ci)
        self.assertIn('| `ci/lint` |', pr)
        self.assertIn('all eight required', ci)
        self.assertIn('linter', ci)
        self.assertIn('unavailable', ci)

    def test_no_project_record_stubs_in_template(self):
        self.assertFalse((ROOT / 'PROJECT_MAP.md').exists())
        self.assertFalse((ROOT / 'DEPENDENCY_REGISTER.md').exists())


if __name__ == '__main__':
    unittest.main()
