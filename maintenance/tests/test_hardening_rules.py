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
        require(read("framework/standards/agents/dev/security.md"), (
            "Scan changes for credentials", "Minimize personal data",
            "retention and deletion", "backup restoration", "path traversal",
            "SSRF", "deserialization", "concurrent record changes",
        ))
        require(read("framework/standards/shared/dependencies.md"), (
            "human project manager", "SBOM", "provenance", "transitive",
        ))
        require(read("framework/standards/agents/supervisor/integration.md"), (
            "migration", "rollback", "tested commit", "SBOM", "release approval",
        ))

    def test_risk_based_testing_does_not_skip_security(self) -> None:
        """Reject a review plan that omits required checks for small changes."""
        require(read("framework/standards/agents/qa/testing.md"), (
            "Risk-based review", "mandatory applicable security",
            "property-based testing", "SSRF", "simultaneous updates", "agent prompt-injection",
            "resource", "client cache expiry", "partial-page updates",
        ))
        require(read("framework/standards/agents/supervisor/delivery-gates.md"), (
            "risk level", "independent", "release integrity",
        ))

    def test_web_resource_placement(self) -> None:
        """Protect head stylesheets and correct script timing rules."""
        require(read("framework/standards/agents/dev/technologies/html.md"), (
            "stylesheets in `head`", "`defer`", "`async`", "`preload`",
            "`prefetch`", "history", "accessibility",
        ))
        require(read("framework/standards/agents/dev/technologies/css.md"), (
            "first visible screen", "end of the body", "WOFF2",
            "`font-display`", "layout shifts", "font preload",
        ))
        require(read("framework/standards/agents/dev/technologies/javascript.md"), (
            "`type=\"module\"`", "`defer`", "`async`",
            "blocking classic scripts", "Do not move scripts to the footer",
        ))

    def test_web_state_and_resource_rules(self) -> None:
        """Keep cache isolation and interaction performance requirements."""
        require(read("framework/standards/shared/performance.md"), (
            "## Resource budgets", "CPU", "memory", "network",
            "Apply the selected interface technology guides",
        ))
        require(read("framework/standards/agents/dev/technologies/html.md"), (
            "Prefetch only likely next resources", "first-view styles",
            "partial-page updates",
        ))
        for path in ("framework/standards/agents/dev/technologies/javascript.md", "framework/standards/agents/dev/technologies/typescript.md", "framework/standards/agents/dev/technologies/react.md"):
            with self.subTest(path=path):
                require(read(path), ("cache", "permission", "state", "request"))
        require(read("framework/standards/agents/dev/technologies/api.md"), (
            "protected responses", "stale", "concurrent", "cache",
        ))

    def test_required_rules_cannot_be_removed_silently(self) -> None:
        """Verify that the assertion helper rejects missing security wording."""
        with self.assertRaisesRegex(AssertionError, "Missing required instruction"):
            require("Only general advice remains.", ("human approval", "rollback"))

    def test_selected_check_runs_without_framework_maintenance(self) -> None:
        """Install one selected script without copying the complete catalog."""
        with tempfile.TemporaryDirectory() as temporary_directory:
            installed = Path(temporary_directory) / "project"
            tool_dir = installed / "standards/shared/tools"
            tool_dir.mkdir(parents=True)
            shutil.copy2(
                ROOT / "framework/standards/shared/tools/check_documentation.py",
                tool_dir / "check_documentation.py",
            )
            docs = installed / "docs"
            docs.mkdir()
            (docs / "spec.md").write_text("# Simple specification\n\nDescribe one result.\n", encoding="utf-8")
            self.assertFalse((installed / "maintenance").exists())
            self.assertFalse((installed / "tools").exists())
            outcome = subprocess.run(
                ["python3", "standards/shared/tools/check_documentation.py", "docs/spec.md"],
                cwd=installed, capture_output=True, text=True, check=False,
            )
            self.assertEqual(outcome.returncode, 0, outcome.stdout + outcome.stderr)


if __name__ == "__main__":
    unittest.main()
