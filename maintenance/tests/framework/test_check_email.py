"""Tests for the HTML email checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks framework/skills/email/scripts/check_email.py: the starter template passes, and each
known problem is found as a failure or a warning.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_email.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "framework" / "skills" / "email" / "scripts" / "check_email.py"
TEMPLATE = ROOT / "framework" / "skills" / "email" / "assets" / "email-template.html"
HEAD = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>T</title></head><body>'


class EmailCheckTest(unittest.TestCase):
    """Each test writes one email file and runs the checker on it."""

    # Run the checker on the HTML. Return the exit code and all output.
    def check(self, html: str, *options: str) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "email.html"
            path.write_text(html, encoding="utf-8")
            result = subprocess.run([sys.executable, "-I", str(SCRIPT), *options, str(path)],
                                    capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_starter_template_passes_with_no_findings(self) -> None:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "--marketing", str(TEMPLATE)],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("0 failures; 0 warnings", result.stdout)

    def test_removed_tags_and_linked_css_fail(self) -> None:
        code, output = self.check(HEAD + '<link rel="stylesheet" href="a.css"><script></script><form></form></body></html>')
        self.assertEqual(code, 1)
        for text in ("linked style sheet", "<script>", "<form>"):
            self.assertIn(text, output)

    def test_image_problems(self) -> None:
        code, output = self.check(HEAD + '<img src="logo.png"><img src="data:image/png;base64,AA" alt="" width="10"></body></html>')
        self.assertEqual(code, 1)
        self.assertIn("without alt text", output)
        self.assertIn("not absolute HTTPS", output)
        self.assertIn("embedded data", output)

    def test_template_tags_and_placeholders_are_allowed_addresses(self) -> None:
        code, output = self.check(HEAD + '<img src="{{logo}}" alt="" width="10"><img src="[https://x]" alt="" width="10">'
                                  '<a href="%unsubscribe_url%">Unsubscribe</a></body></html>', "--marketing")
        self.assertEqual(code, 0, output)

    def test_unsupported_css_is_a_warning(self) -> None:
        code, output = self.check(HEAD + '<div style="display:grid;position:absolute;width:50vw;color:var(--c)">x</div></body></html>')
        self.assertEqual(code, 0, output)
        for text in ("CSS grid", "position", "viewport units", "CSS variables"):
            self.assertIn(text, output)

    def test_css_not_inlined_is_a_warning(self) -> None:
        html = HEAD.replace("</head>", "<style>.a{color:red} @media (max-width:600px){.a{color:blue}}</style></head>")
        code, output = self.check(html + '<p class="a">x</p></body></html>')
        self.assertIn("not inlined", output)
        media_only = HEAD.replace("</head>", "<style>@media (max-width:600px){.a{color:blue}}</style></head>")
        self.assertNotIn("not inlined", self.check(media_only + '<p class="a">x</p></body></html>')[1])

    def test_large_email_fails_for_gmail(self) -> None:
        code, output = self.check(HEAD + "<p>" + "x" * 103_000 + "</p></body></html>")
        self.assertEqual(code, 1)
        self.assertIn("Gmail cuts off", output)

    def test_marketing_email_needs_unsubscribe(self) -> None:
        code, output = self.check(HEAD + '<a href="https://example.com">Shop</a></body></html>', "--marketing")
        self.assertEqual(code, 1)
        self.assertIn("unsubscribe", output)
        self.assertEqual(self.check(HEAD + '<a href="https://example.com">Shop</a></body></html>')[0], 0)

    def test_layout_table_rules(self) -> None:
        code, output = self.check(HEAD + '<table width="800"><tr><td>x</td></tr></table></body></html>')
        self.assertIn('role="presentation"', output)
        self.assertIn("table width 800", output)

    def test_offer_only_in_alt_text_is_a_warning(self) -> None:
        image = '<img src="https://x/b.png" alt="20% off socks" width="10">'
        code, output = self.check(HEAD + image + "</body></html>")
        self.assertEqual(code, 0, output)
        self.assertIn("20% is only in alt text", output)
        self.assertNotIn("only in alt text", self.check(HEAD + image + "<p>20% off socks</p></body></html>")[1])

    def test_offer_match_uses_the_full_number(self) -> None:
        image = '<img src="https://x/b.png" alt="Save $10. Ends today" width="10">'
        self.assertNotIn("only in alt text", self.check(HEAD + image + "<p>Save $10 today</p></body></html>")[1])
        image = '<img src="https://x/b.png" alt="20% off" width="10">'
        self.assertIn("20% is only in alt text", self.check(HEAD + image + "<p>120% happy</p></body></html>")[1])

    def test_vague_link_text_is_a_warning(self) -> None:
        code, output = self.check(HEAD + '<a href="https://x">Click here!</a> <a href="https://y">Book a table</a></body></html>')
        self.assertEqual(code, 0, output)
        self.assertIn('link text "click here"', output)
        self.assertNotIn("book a table", output)

    def test_vague_link_text_split_by_tags_or_spaces(self) -> None:
        links = ('<a href="https://x">Read\n  more</a> <a href="https://y">Click&nbsp;here</a> '
                 '<a href="https://z"><span>Learn</span> <span>more</span></a>')
        output = self.check(HEAD + links + "</body></html>")[1]
        for label in ("read more", "click here", "learn more"):
            self.assertIn(f'link text "{label}"', output)

    def test_json_ld_rules(self) -> None:
        good = '<script type="application/ld+json">{"@type": "DiscountOffer", "price": "10", "priceCurrency": "USD"}</script>'
        code, output = self.check(HEAD.replace("</head>", good + "</head>") + "</body></html>")
        self.assertEqual(code, 0, output)
        self.assertNotIn("<script>", output)
        no_currency = good.replace(', "priceCurrency": "USD"', "")
        self.assertIn("without priceCurrency", self.check(HEAD.replace("</head>", no_currency + "</head>") + "</body></html>")[1])
        broken = '<script type="application/ld+json">{"price": </script>'
        code, output = self.check(HEAD.replace("</head>", broken + "</head>") + "</body></html>")
        self.assertEqual(code, 1)
        self.assertIn("not valid JSON", output)

    def test_text_option_prints_the_reader_view(self) -> None:
        html = HEAD + '<p>Sale</p><img src="https://x/b.png" alt="20% off" width="10"><a href="https://x/shop">Shop socks</a></body></html>'
        code, output = self.check(html, "--text")
        self.assertEqual(code, 0, output)
        self.assertIn("Sale", output)
        self.assertIn("[20% off]", output)
        self.assertIn("Shop socks (https://x/shop)", output)
        self.assertNotIn("T\n", output)

    def test_text_option_separates_cells_and_skips_scripts(self) -> None:
        html = HEAD + '<table role="presentation"><tr><td>Socks</td><td>Shoes</td></tr></table><script>var a=1;</script></body></html>'
        output = self.check(html, "--text")[1]
        self.assertIn("Socks", output)
        self.assertNotIn("SocksShoes", output)
        self.assertNotIn("var a=1;", output)

    def test_missing_file_is_exit_2(self) -> None:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), "/no/such/file.html"], capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
