"""Verify selectable workflows retain execution and approval controls."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
POLICY = 'framework/standards/agents/supervisor/ci-checks.md'
GATES = 'framework/standards/agents/supervisor/delivery-gates.md'


def document(path):
    return (ROOT / path).read_text()


class RequiredGateRules(unittest.TestCase):
    def test_workflows_and_applicable_categories(self):
        policy = document(POLICY)
        for phrase in ('Local directory', 'Git without CI', 'Git with CI', 'CI is optional',
                       'Functional tests', 'Type and static analysis', 'Formatting and lint',
                       'Security tests', 'Performance', 'Secret scanning', 'Dependency review',
                       'short reason for exclusions'):
            self.assertIn(phrase, policy)
        self.assertNotIn('all eight', policy)

    def test_job_must_run_and_have_evidence(self):
        policy = document(POLICY)
        for phrase in ('actual execution', 'exit codes', 'coverage', 'artifacts',
                       'skipped, neutral, stale, or empty', 'BLOCKED'):
            self.assertIn(phrase, policy)

    def test_author_cannot_approve_or_merge(self):
        self.assertIn('author cannot provide independent approval', document(POLICY))
        self.assertIn('author cannot approve or merge their own change', document(GATES))

    def test_missing_required_checks_block_acceptance(self):
        self.assertIn('required failed, blocked, or unexecuted check prevents acceptance', document(GATES))
        self.assertIn('Preserve required controls while resolving failures', document(GATES))

    def test_production_stays_separate(self):
        self.assertIn('release permission separate from merge permission', document(POLICY))
        self.assertIn('explicit human release approval', document(POLICY))
        self.assertIn('direct production writes outside agent assignments', document(GATES))

    def test_security_tools_follow_scope_and_permission(self):
        setup = document('framework/standards/agents/security/security-test-setup.md')
        self.assertIn('Request required approval for a new tool', setup)
        self.assertIn('missing required scanner', setup)
        self.assertIn('inadequate coverage blocks acceptance', setup)

    def test_current_dependency_and_secret_checks(self):
        dep = document('framework/standards/shared/dependencies.md')
        security = document('framework/standards/agents/dev/security.md')
        self.assertIn('when dependencies change', dep)
        self.assertIn('direct and transitive', dep)
        self.assertIn('record its source and age', dep)
        self.assertIn('could contain credentials or private values', security)

    def test_workers_follow_plans_and_supervisor_owns_policy(self):
        preflight = document('framework/standards/agents/dev/task-preflight.md')
        self.assertIn('completed writing review', preflight)
        self.assertIn('supervisor coordinates infrastructure readiness', preflight)
        for path in (GATES, 'framework/standards/agents/dev/implementation.md', 'framework/standards/agents/supervisor/integration.md'):
            self.assertIn('ci-checks.md', document(path))

    def test_platform_limitations_are_explicit(self):
        self.assertIn('supervised integration procedure', document(POLICY))
        self.assertIn('do not enforce branch protection', document(POLICY))

    def test_native_scanner_choice_stays_with_technology(self):
        setup = document('framework/standards/agents/security/security-test-setup.md')
        self.assertNotIn('OWASP ZAP', setup)
        self.assertIn('OWASP ZAP', document('framework/standards/agents/dev/technologies/api.md'))

    def test_configuration_uses_selective_setup(self):
        config = document('framework-info/CONFIGURATION.md')
        self.assertIn('../framework/setup.md', config)
        self.assertIn('unexecuted check passed', config)
        self.assertNotIn('Copy the package contents', config)
