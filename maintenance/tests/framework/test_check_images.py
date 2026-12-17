"""Tests for the image checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the image checker still finds broken images and missing image attributes correctly.
The checker is framework/skills/web-testing/scripts/check_images.mjs. Projects run the checker on their web pages.

The checker needs Playwright and its Chromium browser. Most tests in this test file are skipped until the owner
approves the install of the packages in maintenance/package.json:
    cd maintenance && npm ci --ignore-scripts && npx playwright install chromium

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_images.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

import functools
import http.server
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
import unittest

ROOT = Path(__file__).resolve().parents[3]
CHECKER = ROOT / "framework" / "skills" / "web-testing" / "scripts" / "check_images.mjs"
MAINTENANCE = ROOT / "maintenance"
NODE = shutil.which("node")
HAS_PLAYWRIGHT = (MAINTENANCE / "node_modules" / "@playwright" / "test").is_dir()


# A missing tool fails the test. The message names the tool and its install command, so that the owner can decide.
def require(test: unittest.TestCase, ready: object, tool: str, install: str) -> None:
    """Fail with MISSING DEPENDENCY when the tool is not ready."""
    if not ready:
        test.fail(f"MISSING DEPENDENCY: {tool}. The test did not run. Ask the owner to approve the install: {install}")

# An SVG image. The checker does not flag the size or the format of an SVG image.
LOGO = '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100"><rect width="100" height="100"/></svg>'
GOOD_IMAGE = '<img src="logo.svg" width="100" height="100" alt="Logo">'


# Return a small web page that shows one image at the top of the page.
def page(image: str) -> str:
    return f"<!DOCTYPE html><html lang=\"en\"><head><title>Test</title></head><body>{image}</body></html>"


class ImageCheckTest(unittest.TestCase):
    """Each test serves one temporary web page and runs the checker on that web page."""

    # Start a local web server for a temporary site folder. The tests never use a real site.
    def setUp(self) -> None:
        require(self, NODE, "node", "brew install node")
        self.folder = tempfile.TemporaryDirectory()
        self.site = Path(self.folder.name)
        (self.site / "logo.svg").write_text(LOGO, encoding="utf-8")
        handler = functools.partial(QuietHandler, directory=str(self.site))
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.folder.cleanup()

    # Write one page, run the checker on the page at one screen width, and return the exit code and the output.
    # The checker finds Playwright from its working folder.
    def run_check(self, image: str, folder: Path = MAINTENANCE, env: dict | None = None) -> tuple[int, str]:
        (self.site / "index.html").write_text(page(image), encoding="utf-8")
        url = f"http://127.0.0.1:{self.server.server_address[1]}/index.html"
        result = subprocess.run([NODE, str(CHECKER), "--viewports", "375", url], cwd=folder, env=env,
                                capture_output=True, text=True, check=False, timeout=120)
        return result.returncode, result.stdout + result.stderr

    def test_no_url_is_exit_2(self) -> None:
        result = subprocess.run([NODE, str(CHECKER)], cwd=self.site, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("Give one or more URLs", result.stderr)

    # Node.js also finds packages in NODE_PATH and in the global folders below HOME, or USERPROFILE on Windows.
    # The test removes these, so that the result does not depend on the packages of this computer.
    # On Windows, Node.js also looks in each parent folder of the temporary folder, such as the home folder.
    def test_missing_playwright_is_exit_2(self) -> None:
        env = {key: value for key, value in os.environ.items() if key != "NODE_PATH"}
        env["HOME"] = env["USERPROFILE"] = str(self.site)
        code, output = self.run_check(GOOD_IMAGE, folder=self.site, env=env)
        self.assertEqual(code, 2, output)
        self.assertIn("Playwright is not installed", output)

    def test_good_image_passes(self) -> None:
        require(self, HAS_PLAYWRIGHT, "Playwright in maintenance/", "cd maintenance && npm ci --ignore-scripts && npx playwright install chromium")
        code, output = self.run_check(GOOD_IMAGE)
        self.assertEqual(code, 0, output)
        self.assertIn("0 images fail", output)

    def test_broken_image_fails(self) -> None:
        require(self, HAS_PLAYWRIGHT, "Playwright in maintenance/", "cd maintenance && npm ci --ignore-scripts && npx playwright install chromium")
        code, output = self.run_check('<img src="missing.png" width="100" height="100" alt="Missing">')
        self.assertEqual(code, 1, output)
        self.assertIn("BROKEN", output)

    def test_image_without_size_attributes_fails(self) -> None:
        require(self, HAS_PLAYWRIGHT, "Playwright in maintenance/", "cd maintenance && npm ci --ignore-scripts && npx playwright install chromium")
        code, output = self.run_check('<img src="logo.svg" alt="Logo">')
        self.assertEqual(code, 1, output)
        self.assertIn("NO_DIMENSIONS", output)

    def test_lazy_image_at_top_of_page_fails(self) -> None:
        require(self, HAS_PLAYWRIGHT, "Playwright in maintenance/", "cd maintenance && npm ci --ignore-scripts && npx playwright install chromium")
        code, output = self.run_check('<img src="logo.svg" width="100" height="100" alt="Logo" loading="lazy">')
        self.assertEqual(code, 1, output)
        self.assertIn("LAZY_ABOVE_FOLD", output)


# A web server that does not print a line for each request, so the test output stays short.
class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        pass


if __name__ == "__main__":
    unittest.main()
