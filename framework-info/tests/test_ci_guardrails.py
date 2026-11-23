"""Check that required integration and release safeguards remain documented."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
CHECKS = (
    'ci/tests', 'ci/type-and-static', 'ci/code-standards', 'ci/lint',
    'ci/security', 'ci/performance', 'ci/secret-scan', 'ci/dependency-scan',
)


def document(path: str) -> str:
    """Read the tested source document."""
    return (ROOT / path).read_text(encoding='utf-8')


class RequiredGateRules(unittest.TestCase):
    def test_eight_required_status_checks(self) -> None:
        policy = document('framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md')
        for name in CHECKS:
            with self.subTest(check=name):
                self.assertIn(f'`{name}`', policy)

    def test_job_must_run_and_have_evidence(self) -> None:
        policy = document('framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md')
        for phrase in ('skipped', 'execution evidence', 'fail', 'current merge candidate'):
            self.assertIn(phrase, policy)

    def test_no_implementation_or_review_merge(self) -> None:
        policy = document('framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md')
        self.assertIn('No implementing or reviewing agent may push or merge', policy)
        self.assertIn('authorized human', policy)
        self.assertIn('orchestration agent', policy)

    def test_unchecked_human_request_cannot_bypass(self) -> None:
        policy = document('framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md')
        self.assertIn('Human authorization does not replace', policy)
        self.assertIn('Refuse a merge request', policy)

    def test_production_stays_separate(self) -> None:
        policy = document('framework/standards/agents/supervisor/CI_REQUIRED_CHECKS.md')
        self.assertIn('No agent may push, upload, or deploy', policy)
        self.assertIn('explicit human release approval', policy)

    def test_security_framework_is_prerequisite(self) -> None:
        setup = document('framework/standards/agents/security/SECURITY_TEST_SETUP.md')
        preflight = document('framework/standards/agents/dev/TASK_PREFLIGHT.md')
        self.assertIn('stop affected work', setup)
        self.assertIn('permission before installation', setup)
        self.assertIn('Stop and notify', preflight)

    def test_fresh_scans(self) -> None:
        dep = document('docs/standards/DEPENDENCIES.md')
        security = document('docs/standards/SECURITY.md')
        self.assertIn('every pull request', dep)
        self.assertIn('direct and transitive', dep)
        self.assertIn('before every merge', security)

    def test_preflight_and_agents_link_policy(self) -> None:
        for path in ('framework/standards/agents/dev/implementation.md', 'framework/standards/agents/dev/TASK_PREFLIGHT.md',
                     'framework/standards/agents/supervisor/DELIVERY_GATES.md',
                     'docs/standards/GIT_WORKFLOW.md'):
            with self.subTest(path=path):
                self.assertIn('CI_REQUIRED_CHECKS.md', document(path))

    def test_missing_platform_protection_requires_supervised_gate(self) -> None:
        git = document('docs/standards/GIT_WORKFLOW.md')
        self.assertIn('documented supervised human merge decision', git)
        self.assertIn('weaker than enforced branch protection', git)

    def test_native_web_scanner_in_technology_guide(self) -> None:
        generic = document('framework/standards/agents/security/SECURITY_TEST_SETUP.md')
        api = document('docs/technologies/API.md')
        self.assertNotIn('OWASP ZAP', generic)
        self.assertIn('OWASP ZAP', api)

    def test_maintenance_only_in_framework_info(self) -> None:
        self.assertTrue((ROOT / 'framework-info/CONFIGURATION.md').exists())
        self.assertIn('Do not use a manual checklist as a replacement',
                      document('framework-info/CONFIGURATION.md'))


if __name__ == '__main__':
    unittest.main()
