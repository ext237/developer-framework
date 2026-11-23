"""Protect required performance rules from accidental removal."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


def read(relative_path: str) -> str:
    """Return the exact local development instruction file."""
    return (ROOT / relative_path).read_text(encoding="utf-8")


class PerformanceRulesTests(unittest.TestCase):
    """Check the rules that each source review must apply."""

    def test_priority_and_impact_rules(self) -> None:
        """Require shared priorities and a mandatory impact assessment."""
        coding = read("framework/standards/agents/dev/coding.md")
        performance = read("framework/standards/shared/performance.md")
        agents = read("framework/standards/agents/dev/implementation.md")
        self.assertIn("## Decision priorities", coding)
        self.assertIn("Security and correctness", coding)
        self.assertIn("Accessibility and reliability", coding)
        self.assertIn("Assess performance for every source-code change", coding)
        self.assertIn("## 1. Required impact assessment", performance)
        self.assertIn("NO MATERIAL IMPACT EXPECTED", performance)
        self.assertIn("MEASUREMENT REQUIRED", performance)
        self.assertIn("Read `framework/standards/shared/performance.md` before every source-code change", agents)

    def test_technology_and_review_coverage(self) -> None:
        """Require review rules for all supported formats and gates."""
        for guide in (ROOT / "framework/standards/agents/dev/technologies").glob("*.md"):
            if guide.name == "README.md":
                continue
            with self.subTest(guide=guide.name):
                text = guide.read_text(encoding="utf-8")
                self.assertIn("performance", text.lower())
                self.assertIn("performance impact assessment", text.lower())
        for file in (
            "framework/standards/agents/dev/implementation.md",
            "framework/standards/agents/supervisor/delivery-gates.md",
            "framework/standards/agents/qa/testing.md",
            ".github/PULL_REQUEST_TEMPLATE.md",
            ".github/ISSUE_TEMPLATE/implementation.md",
        ):
            with self.subTest(file=file):
                self.assertIn("performance", read(file).lower())

    def test_web_targets_and_css_review(self) -> None:
        """Require measurable web targets and CSS-specific checks."""
        html = read("framework/standards/agents/dev/technologies/html.md")
        css = read("framework/standards/agents/dev/technologies/css.md")
        for item in ("2.5 seconds", "200 milliseconds", "0.1"):
            self.assertIn(item, html)
        for item in ("blocking requests", "layout", "paint", "will-change", "CSS coverage"):
            self.assertIn(item, css)


if __name__ == "__main__":
    unittest.main()
