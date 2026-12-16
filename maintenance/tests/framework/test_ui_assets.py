"""Tests for the UI component assets in the ui-* skills.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks two things:
1. The component styles use the tokens from the css skill's tokens template. No component style has a color value,
   and no token has a fallback value. A fallback is correct only for a data value that the HTML or a script sets.
2. Each component works in the light theme, the dark theme, and the dark theme at 320 pixels: no axe failure,
   no script error, and 3:1 contrast for the chart shapes and the tooltip.

Part 2 needs Node.js, Playwright and its Chromium browser, and axe-core. Those tests are skipped until the owner
approves the install of the packages in maintenance/package.json:
    cd maintenance && npm ci --ignore-scripts && npx playwright install chromium

How to run this test file:
    Run this test file when a file in a ui-* skill's assets/, the css tokens template, or this test changes. Also run it when the owner asks, and before a release.

    Run this test file only:  python3 -I maintenance/tests/framework/test_ui_assets.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import functools
import http.server
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import threading
import unittest

ROOT = Path(__file__).resolve().parents[3]
SKILLS = ROOT / "framework" / "skills"
MAINTENANCE = ROOT / "maintenance"
HELPER = Path(__file__).resolve().parent / "ui_themes.mjs"
TOKENS = SKILLS / "css" / "assets" / "tokens-template.css"
MOTION = SKILLS / "ui-motion" / "assets" / "motion-tokens-template.css"
BASE = SKILLS / "css" / "assets" / "base-template.css"
NODE = shutil.which("node")
HAS_PACKAGES = (MAINTENANCE / "node_modules" / "@playwright" / "test").is_dir() and (
    MAINTENANCE / "node_modules" / "axe-core"
).is_dir()


# A missing tool fails the test. The message names the tool and its install command, so that the owner can decide.
def require(test: unittest.TestCase, ready: object, tool: str, install: str) -> None:
    """Fail with MISSING DEPENDENCY when the tool is not ready."""
    if not ready:
        test.fail(f"MISSING DEPENDENCY: {tool}. The test did not run. Ask the owner to approve the install: {install}")

# Data values that the HTML or a script sets. Only these can have a fallback value.
DATA_VALUES = {"--value", "--index", "--depth", "--toast-offset", "--target"}
COLOR_VALUE = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|light-dark)\(")

# The components, their demo HTML, and the actions that show their hidden parts.
COMPONENTS = [
    {"name": "notice", "folder": "ui-components/assets/notice", "html": "notice.html"},
    {"name": "status-pill", "folder": "ui-components/assets/status-pill", "html": "status-pill.html"},
    {"name": "steps", "folder": "ui-components/assets/steps", "html": "steps.html"},
    {"name": "tabs", "folder": "ui-components/assets/tabs", "html": "tabs.html"},
    {"name": "theme-switch", "folder": "ui-components/assets/theme-switch", "html": "theme-switch.html"},
    {
        "name": "tooltip",
        "folder": "ui-components/assets/tooltip",
        "html": "tooltip.html",
        "action": "document.querySelector('[data-tooltip=\"tip-archive\"]').focus()",
        "graphics": [{"selector": ".tooltip:popover-open", "against": "page"}],
    },
    {"name": "treegrid", "folder": "ui-hierarchy/assets/treegrid", "html": "treegrid.html"},
    {"name": "sidebar", "folder": "ui-navigation/assets/sidebar", "html": "sidebar.html"},
    {"name": "banner", "folder": "ui-notifications/assets/banner", "html": "banner.html"},
    {
        "name": "notification-center",
        "folder": "ui-notifications/assets/notification-center",
        "html": "notification-center.html",
        "action": "document.querySelector('.notification-center__button').click()",
    },
    {
        "name": "toast",
        "folder": "ui-notifications/assets/toast",
        "html": "toast.html",
        "action": "import('./toast.js').then((m) => { m.showToast('Order saved', { type: 'success', actionLabel: 'Undo',"
        " onAction: () => {} }); m.showToast('Low stock', { type: 'warning' }); })",
    },
    {
        "name": "chart",
        "folder": "ui-charts/assets",
        "html": "chart-template.html",
        "graphics": [
            {"selector": ".chart__bar", "against": "page"},
            {"selector": ".progress-row__fill", "against": "parent"},
        ],
    },
]


# Return each component style file. The motion tokens template is a tokens file, not a component.
def component_styles() -> list[Path]:
    return sorted(path for path in SKILLS.glob("ui-*/assets/**/*.css") if path != MOTION)


# Return the custom properties that a CSS text defines.
def defined_names(text: str) -> set[str]:
    return set(re.findall(r"(--[a-z0-9-]+)\s*:", text))


class TokenUseTest(unittest.TestCase):
    """The component styles use tokens only. This part needs no browser."""

    def test_component_styles_have_no_color_values(self) -> None:
        problems = []
        for path in component_styles():
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if COLOR_VALUE.search(line):
                    problems.append(f"{path.relative_to(ROOT)}:{number}: {line.strip()}")
        self.assertEqual(problems, [], "Put each color in the tokens template, and use the token")

    def test_tokens_have_no_fallback_values(self) -> None:
        problems = []
        for path in component_styles():
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                for name in re.findall(r"var\((--[a-z0-9-]+)\s*,", line):
                    if name not in DATA_VALUES:
                        problems.append(f"{path.relative_to(ROOT)}:{number}: {name}")
        self.assertEqual(problems, [], "Remove the fallback value. Only data values can have one")

    def test_each_used_token_is_defined(self) -> None:
        shared = defined_names(TOKENS.read_text(encoding="utf-8") + MOTION.read_text(encoding="utf-8"))
        problems = []
        for path in component_styles():
            text = path.read_text(encoding="utf-8")
            missing = set(re.findall(r"var\((--[a-z0-9-]+)", text)) - shared - defined_names(text) - DATA_VALUES
            problems += [f"{path.relative_to(ROOT)}: {name}" for name in sorted(missing)]
        self.assertEqual(problems, [], "Add the token to the tokens template, or define it in the component")


# Return a test page for one component: the tokens, the base styles, the component styles, the demo, and the scripts.
def test_page(component: dict, folder: Path) -> str:
    fragment = (folder / component["html"]).read_text(encoding="utf-8")
    styles = "".join(f'<link rel="stylesheet" href="./{path.name}">' for path in sorted(folder.glob("*.css")))
    scripts = "".join(
        f'<script type="module" src="./{path.name}"></script>'
        for path in sorted(folder.glob("*.js"))
        if path.name not in fragment
    )
    head = (folder / "theme-head.html").read_text(encoding="utf-8") if (folder / "theme-head.html").is_file() else ""
    return (
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
        f'<title>{component["name"]} test</title><meta name="color-scheme" content="light dark">'
        '<link rel="stylesheet" href="../tokens.css"><link rel="stylesheet" href="../motion.css">'
        f'<link rel="stylesheet" href="../base.css">{styles}{head}</head>'
        f'<body><main><h1>{component["name"]}</h1>{fragment}</main>{scripts}</body></html>'
    )


class ThemeTest(unittest.TestCase):
    """Each component in the light theme, the dark theme, and the dark theme at 320 pixels."""

    # Build a temporary site with one test page for each component, and serve it.
    def setUp(self) -> None:
        require(self, NODE, "node", "brew install node")
        require(self, HAS_PACKAGES, "Playwright and axe-core in maintenance/", "cd maintenance && npm ci --ignore-scripts && npx playwright install chromium")
        self.folder = tempfile.TemporaryDirectory()
        site = Path(self.folder.name)
        shutil.copy(TOKENS, site / "tokens.css")
        shutil.copy(MOTION, site / "motion.css")
        shutil.copy(BASE, site / "base.css")
        for component in COMPONENTS:
            target = site / component["name"]
            shutil.copytree(SKILLS / component["folder"], target)
            (target / "test.html").write_text(test_page(component, target), encoding="utf-8")
        handler = functools.partial(QuietHandler, directory=str(site))
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.config = site / "config.json"
        self.config.write_text(
            json.dumps({"baseUrl": f"http://127.0.0.1:{self.server.server_port}", "components": COMPONENTS}),
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.folder.cleanup()

    def test_each_component_passes_in_each_theme(self) -> None:
        result = subprocess.run(
            [NODE, str(HELPER), str(self.config)], capture_output=True, text=True, check=False, timeout=300
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        problems = [
            f"{row['component']} [{row['mode']}]: {problem}"
            for row in json.loads(result.stdout)
            for problem in row["axe"] + row["contrast"] + row["errors"]
        ]
        self.assertEqual(problems, [], "\n" + "\n".join(problems))


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """A file server that does not print a line for each request."""

    def log_message(self, format: str, *args: object) -> None:
        pass


if __name__ == "__main__":
    unittest.main()
