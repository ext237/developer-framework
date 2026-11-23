"""Verify that essential security and web delivery rules remain linked."""

from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


def read(relative_path: str) -> str:
    """Read one instruction file relative to the working package root."""
    return (ROOT / relative_path).read_text(encoding="utf-8")


def require(text: str, phrases: tuple[str, ...]) -> None:
    """Reject an incomplete instruction document."""
    for phrase in phrases:
        if phrase not in text:
            raise AssertionError(f"Missing required instruction: {phrase}")


class HardeningRulesTests(unittest.TestCase):
    """Check safety gates and source-specific instructions."""

    def test_agent_trust_and_approval_boundaries(self) -> None:
        """Keep untrusted content from authorizing extra work."""
        require(read("framework/standards/agents/dev/implementation.md"), ("agent-security.md", "performance", "Stop and report unsafe work"))
        require(read("framework/standards/shared/agent-security.md"), (
            "repository text", "tool output", "required approval", "secrets",
            "unapproved services", "Preserve required tests", "unexecuted checks",
        ))
        require(read("framework/standards/agents/security/agent-input-checks.md"), (
            "forged tool output", "secret access", "unauthorized action", "evidence",
        ))

    def test_data_lifecycle_and_supply_chain(self) -> None:
        """Keep secret scanning, retention, provenance, and release rules."""
        require(read("docs/standards/SECURITY.md"), (
            "Scan changes for credentials", "Minimize personal data",
            "retention and deletion", "backup restoration", "path traversal",
            "SSRF", "deserialization", "concurrent record changes",
        ))
        require(read("docs/standards/DEPENDENCIES.md"), (
            "human project manager", "SBOM", "provenance", "transitive",
        ))
        require(read("docs/standards/GIT_WORKFLOW.md"), (
            "migration", "rollback", "tested commit", "SBOM", "release approval",
        ))

    def test_risk_based_testing_does_not_skip_security(self) -> None:
        """Reject a review plan that omits required checks for small changes."""
        require(read("docs/standards/TESTING_QA.md"), (
            "Risk-based review", "mandatory applicable security",
            "property-based testing", "SSRF", "simultaneous updates", "agent prompt-injection",
            "resource", "client cache expiry", "partial-page updates",
        ))
        require(read("framework/standards/agents/supervisor/delivery-gates.md"), (
            "risk level", "independent", "release integrity",
        ))

    def test_web_resource_placement(self) -> None:
        """Protect head stylesheets and correct script timing rules."""
        require(read("docs/technologies/HTML.md"), (
            "stylesheets in `head`", "`defer`", "`async`", "`preload`",
            "`prefetch`", "history", "accessibility",
        ))
        require(read("docs/technologies/CSS.md"), (
            "first visible screen", "end of the body", "WOFF2",
            "`font-display`", "layout shifts", "font preload",
        ))
        require(read("docs/technologies/JAVASCRIPT.md"), (
            "`type=\"module\"`", "`defer`", "`async`",
            "blocking classic scripts", "Do not move scripts to the footer",
        ))

    def test_web_state_and_resource_rules(self) -> None:
        """Keep cache isolation and interaction performance requirements."""
        require(read("docs/standards/PERFORMANCE.md"), (
            "## Resource budgets", "CPU", "memory", "network",
            "Apply the selected interface technology guides",
        ))
        require(read("docs/technologies/HTML.md"), (
            "Prefetch only likely next resources", "first-view styles",
            "partial-page updates",
        ))
        for path in ("docs/technologies/JAVASCRIPT.md", "docs/technologies/TYPESCRIPT.md", "docs/technologies/REACT.md"):
            with self.subTest(path=path):
                require(read(path), ("cache", "permission", "state", "request"))
        require(read("docs/technologies/API.md"), (
            "protected responses", "stale", "concurrent", "cache",
        ))

    def test_required_rules_cannot_be_removed_silently(self) -> None:
        """Verify that the assertion helper rejects missing security wording."""
        with self.assertRaisesRegex(AssertionError, "Missing required instruction"):
            require("Only general advice remains.", ("human approval", "rollback"))

    def test_project_copy_without_maintenance_folder(self) -> None:
        """Check the actual copy-delete-use installation sequence."""
        with tempfile.TemporaryDirectory() as temporary_directory:
            installed = Path(temporary_directory) / "project"
            shutil.copytree(ROOT, installed, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            shutil.rmtree(installed / "framework-info")
            self.assertFalse((installed / "framework-info").exists())
            self.assertTrue((installed / "tools/check_documentation.py").exists())
            self.assertTrue((installed / "framework/standards/shared/agent-security.md").exists())
            self.assertTrue((installed / "docs/technologies/JAVASCRIPT.md").exists())
            outcome = subprocess.run(
                ["python3", "tools/check_documentation.py", "AGENTS.md", "docs/technologies/JAVASCRIPT.md"],
                cwd=installed, capture_output=True, text=True, check=False,
            )
            self.assertEqual(outcome.returncode, 0, outcome.stdout + outcome.stderr)


if __name__ == "__main__":
    unittest.main()
