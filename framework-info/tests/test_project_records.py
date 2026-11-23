"""Verify project map, dependency register, and required lint gates."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


def read(path: str) -> str:
    """Read an owned policy document."""
    return (ROOT / path).read_text(encoding='utf-8')


class ProjectRecords(unittest.TestCase):
    def test_map_created_at_setup(self):
        self.assertIn('creates root `PROJECT_MAP.md`', read('framework/standards/agents/supervisor/AGENTS.md'))
        self.assertIn('create `PROJECT_MAP.md`', read('framework-info/README.md'))

    def test_agent_can_update_map_after_task(self):
        role = read('framework/standards/agents/supervisor/AGENTS.md')
        self.assertIn('project map', read('framework/standards/agents/dev/task-preflight.md'))
        self.assertIn('developer updates affected map entries', role)
        self.assertIn('same feature branch', read('framework/standards/agents/dev/implementation.md'))
        self.assertIn('An unrelated change requires no map rewrite', role)

    def test_orchestrator_checks_map_after_ci(self):
        role = read('framework/standards/agents/supervisor/AGENTS.md')
        self.assertIn('After required checks pass', role)
        self.assertIn('Request corrections', role)
        self.assertIn('Recheck affected evidence after corrections', role)
        self.assertIn('Assign an authorized human to final acceptance', role)

    def test_restrictions_cannot_be_self_granted(self):
        role = read('framework/standards/agents/supervisor/AGENTS.md')
        self.assertIn('Restriction changes require prior human authorization', role)
        self.assertIn('permissions and the acceptance process enforce access boundaries', role)
        self.assertIn('restricted paths', role)

    def test_register_fields_and_maintenance(self):
        dep = read('framework/standards/shared/dependencies.md')
        for term in ('DEPENDENCY_REGISTER.md', 'Resolved version', 'Why needed',
                     'Official upstream URL', 'Last security review (UTC)',
                     'Result and evidence', 'same feature PR', 'lockfiles'):
            with self.subTest(field=term):
                self.assertIn(term, dep)

    def test_register_distinguishes_direct_and_transitive(self):
        dep = read('framework/standards/shared/dependencies.md')
        self.assertIn('direct third-party', dep)
        self.assertIn('machine-readable SBOM', dep)
        self.assertIn('transitive', dep)
        self.assertIn('virus-free', dep)

    def test_lint_evidence_is_required_for_applicable_code(self):
        ci = read('framework/standards/agents/supervisor/ci-checks.md')
        dev = read('framework/standards/agents/dev/implementation.md')
        self.assertIn('Formatting and lint', ci)
        self.assertIn('Applicable code changes', ci)
        self.assertIn('Run native format and lint checks', dev)
        self.assertIn('required native formatting or naming check cannot run', dev)
        self.assertIn('Applicable checks, actual results, and evidence', read('.github/PULL_REQUEST_TEMPLATE.md'))

    def test_no_project_record_stubs_in_template(self):
        self.assertFalse((ROOT / 'PROJECT_MAP.md').exists())
        self.assertFalse((ROOT / 'DEPENDENCY_REGISTER.md').exists())


if __name__ == '__main__':
    unittest.main()
