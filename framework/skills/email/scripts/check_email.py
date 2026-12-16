#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Check an HTML email for problems that break it in email apps, before a test send.

Usage: check_email.py [--marketing] [--text] <file.html> [<file.html> ...]

An inliner moves the CSS into style attributes. It does not tell you whether the email works in
Gmail, Outlook, or Apple Mail. This checker finds the known problems in the code:

- size: Gmail cuts off a message over about 102 KB.
- removed parts: scripts, forms, frames, video, and linked style sheets.
- CSS that many email apps ignore: grid, flex, position, float, CSS variables, web fonts, viewport units.
- CSS that is not inlined, when the <style> block has rules outside @media.
- images: alt text, absolute HTTPS addresses, embedded data, and SVG.
- links: script links and empty links.
- accessibility: the language, the character set, the title, and role="presentation" on layout tables.
- AI readers: a price or a percentage only in alt text, vague link text such as "click here",
  JSON-LD that is not valid JSON, and a JSON-LD price without priceCurrency.
- --marketing: an unsubscribe link, such as Mailgun's %unsubscribe_url%.
- --text: print the text that an AI reader or a reader with images off gets, and do not check.

The checker reads the code only. It does not replace a test send to real email apps.
Template tags, such as {{name}} and %recipient.name%, and [placeholders] are allowed as addresses.
Uses only the Python standard library.

Exit codes: 0 = no failures, 1 = failures, 2 = a file does not exist.
"""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

CLIP_BYTES = 102_000
WARN_BYTES = 80_000
MAX_WIDTH = 640
REMOVED_TAGS = {"script", "form", "iframe", "video", "audio", "embed", "object", "frameset"}
UNSUBSCRIBE = re.compile(r"unsubscribe|%unsubscribe_url%|%tag_unsubscribe_url%", re.I)
OFFER = re.compile(r"[$€£¥]\s?\d(?:[\d.,]*\d)?|\d(?:[\d.,]*\d)?\s?%")  # A price or a percentage.
VAGUE_LINKS = {"click here", "here", "read more", "learn more", "more", "this link", "click"}
BLOCK_TAGS = {"p", "br", "tr", "li", "div", "h1", "h2", "h3", "h4", "h5", "h6", "table"}
CELL_TAGS = {"td", "th"}  # The reader view puts a space between table cells.
TEMPLATE_TAG = re.compile(r"^(\{\{.*\}\}|%[\w.]+%|\*\|.*\|\*|\[.*\])$")  # Template tags and [placeholders].

# Each CSS pattern, the problem, and what to use. Each one is a warning, because some email apps support it.
CSS_PATTERNS = [
    (re.compile(r"display\s*:\s*(inline-)?grid|grid-template", re.I),
     "CSS grid: Gmail and classic Outlook for Windows remove it. Use tables for the layout."),
    (re.compile(r"display\s*:\s*(inline-)?flex|justify-content|align-items|flex-direction", re.I),
     "flexbox: classic Outlook for Windows ignores it, and Gmail removes most of its properties. Use tables for the layout."),
    (re.compile(r"position\s*:\s*(absolute|fixed|relative|sticky)", re.I),
     "position: many email apps remove it. Use tables, padding, and alignment."),
    (re.compile(r"(?<![\w-])float\s*:", re.I),
     "float: classic Outlook for Windows ignores it. Use table cells or the align attribute."),
    (re.compile(r"var\(\s*--|(?<![\w-])--[\w-]+\s*:", re.I),
     "CSS variables: Gmail and other apps ignore them. Write each value."),
    (re.compile(r"@font-face|@import", re.I),
     "@font-face or @import: Gmail removes them. Add a fallback font stack to each font-family."),
    (re.compile(r"\d\s*(vw|vh|vmin|vmax)\b", re.I),
     "viewport units: many email apps ignore them. Use px or %."),
]


class EmailParser(HTMLParser):
    """Collects the facts that the checks need, with the line of each finding."""

    # Start with empty lists.
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.findings: list[tuple[bool, int, str]] = []  # (failed, line, message)
        self.styles: list[tuple[int, str]] = []          # (line, CSS from a style block or a style attribute)
        self.style_blocks: list[tuple[int, str]] = []
        self.in_style = False
        self.lang = self.charset = self.title = False
        self.links: list[str] = []
        self.inline_count = 0
        self.in_title = self.in_json = self.in_script = False
        self.text: list[str] = []                       # The reader's view: text, [alt text], and (link address)
        self.body_text: list[str] = []                  # Text only, without alt text
        self.alts: list[tuple[int, str]] = []
        self.link: tuple[int, str, list[str]] | None = None  # (line, address, text) of the open link
        self.json_blocks: list[tuple[int, str]] = []

    # Record one finding.
    def add(self, failed: bool, message: str) -> None:
        self.findings.append((failed, self.getpos()[0], message))

    # Check each start tag and its attributes. Each tag with checks has its own method.
    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {name: (value or "") for name, value in attrs}
        if "style" in values:
            self.styles.append((self.getpos()[0], values["style"]))
            self.inline_count += 1
        handlers = {"img": self.check_image, "a": self.check_link, "table": self.check_table, "link": self.check_stylesheet,
                    "html": self.see_html, "meta": self.see_meta}
        if tag in BLOCK_TAGS:
            self.text.append("\n")
        elif tag in CELL_TAGS:
            self.text.append(" ")
            self.body_text.append(" ")
        if tag == "script" and values.get("type", "").lower() == "application/ld+json":
            self.in_json = True
            self.json_blocks.append((self.getpos()[0], ""))
        elif tag in REMOVED_TAGS:
            self.in_script = self.in_script or tag == "script"
            self.add(True, f"<{tag}>: email apps remove it. Link to a web page for this content.")
        elif tag in handlers:
            handlers[tag](values)
        elif tag == "svg":
            self.add(False, "inline SVG: Gmail and Outlook do not show it. Use a PNG or a JPEG.")
        self.title = self.title or tag == "title"
        self.in_title = self.in_title or tag == "title"
        self.in_style = self.in_style or tag == "style"
        if values.get("background") and not values.get("bgcolor"):
            self.add(False, "background image without a background color: add bgcolor for the apps that do not show it.")

    # Record the language of the email.
    def see_html(self, values: dict[str, str]) -> None:
        self.lang = bool(values.get("lang"))

    # Record the character set of the email.
    def see_meta(self, values: dict[str, str]) -> None:
        self.charset = self.charset or "charset" in values or "charset=" in values.get("content", "").lower()

    # A linked style sheet fails, because email apps do not load it.
    def check_stylesheet(self, values: dict[str, str]) -> None:
        if "stylesheet" in values.get("rel", "").lower():
            self.add(True, "linked style sheet: email apps do not load it. Put the CSS in the email and inline it.")

    # The checks for one image.
    def check_image(self, values: dict[str, str]) -> None:
        src = values.get("src", "").strip()
        alt = values.get("alt", "").strip()
        if alt:
            self.alts.append((self.getpos()[0], alt))
            self.text.append(f" [{alt}] ")
            if self.link:
                self.link[2].append(alt)
        if "alt" not in values:
            self.add(True, f"image without alt text: {src[:60]}. Use alt=\"\" for an image that is only decoration.")
        if src.startswith("data:"):
            self.add(False, "image as embedded data: Gmail does not show it. Host the image, and use its HTTPS address.")
        elif src and not TEMPLATE_TAG.match(src) and not src.lower().startswith("https://"):
            self.add(True, f"image address is not absolute HTTPS: {src[:60]}")
        if src.lower().split("?")[0].endswith(".svg"):
            self.add(False, "SVG image: Gmail and Outlook do not show it. Use a PNG or a JPEG.")
        if "width" not in values:
            self.add(False, f"image without a width attribute: classic Outlook shows it at full size. {src[:60]}")

    # The checks for one link.
    def check_link(self, values: dict[str, str]) -> None:
        href = values.get("href", "").strip()
        self.links.append(href)
        self.link = (self.getpos()[0], href, [])
        if href.lower().startswith("javascript:"):
            self.add(True, "script link: email apps remove it.")
        elif href in ("", "#"):
            self.add(False, "link with no address.")

    # The checks for one table.
    def check_table(self, values: dict[str, str]) -> None:
        if values.get("role") != "presentation":
            self.add(False, "table without role=\"presentation\": screen readers read a layout table as data.")
        width = values.get("width", "") + " " + values.get("style", "")
        for match in re.finditer(r"(?<![\w-])(\d{3,4})(px)?(?![\d%])", width):
            if int(match.group(1)) > MAX_WIDTH:
                self.add(False, f"table width {match.group(1)}: keep the content {MAX_WIDTH} pixels wide or less.")

    # Track the end of a style block.
    def handle_endtag(self, tag: str) -> None:
        if tag == "style":
            self.in_style = False
        elif tag == "title":
            self.in_title = False
        elif tag == "script":
            self.in_json = self.in_script = False
        elif tag == "a" and self.link:
            self.close_link()
        elif tag in BLOCK_TAGS:
            self.text.append("\n")

    # Check the text of the link that ends, and add its address to the reader's view.
    def close_link(self) -> None:
        line, href, words = self.link or (0, "", [])
        label = re.sub(r"\s+", " ", re.sub(r"[^\w\s]", "", " ".join(words))).strip().lower()
        if label in VAGUE_LINKS:
            self.findings.append((False, line, f'link text "{label}": say where the link goes. AI readers and screen readers use the link text.'))
        if href:
            self.text.append(f" ({href}) ")
        self.link = None

    # Keep the text of each style block.
    def handle_data(self, data: str) -> None:
        if self.in_style:
            self.styles.append((self.getpos()[0], data))
            self.style_blocks.append((self.getpos()[0], data))
        elif self.in_json:
            line, block = self.json_blocks[-1]
            self.json_blocks[-1] = (line, block + data)
        elif not self.in_title and not self.in_script:
            self.text.append(data)
            self.body_text.append(data)
            if self.link:
                self.link[2].append(data)


# Remove @media blocks, and return the CSS that stays.
def outside_media(css: str) -> str:
    result, depth, index = [], 0, 0
    while index < len(css):
        if depth == 0 and css.startswith("@media", index):
            start = css.find("{", index)
            if start < 0:
                break
            depth, index = 1, start + 1
            while index < len(css) and depth:
                depth += {"{": 1, "}": -1}.get(css[index], 0)
                index += 1
            continue
        result.append(css[index])
        index += 1
    return "".join(result)


# Return True when a JSON-LD value sets a price without a currency, at any depth.
def price_without_currency(value: object) -> bool:
    if isinstance(value, dict):
        if "price" in value and "priceCurrency" not in value:
            return True
        return any(price_without_currency(item) for item in value.values())
    if isinstance(value, list):
        return any(price_without_currency(item) for item in value)
    return False


# The checks for AI readers: offer facts only in alt text, and the JSON-LD blocks.
def check_ai_readers(parser: EmailParser) -> list[tuple[bool, int, str]]:
    findings = []
    body = " ".join(parser.body_text)
    for line, alt in parser.alts:
        missing = [fact for fact in OFFER.findall(alt)
                   if not re.search(r"(?<![\d.,])" + re.escape(fact) + r"(?!\d)", body)]
        if missing:
            findings.append((False, line, f"{missing[0]} is only in alt text: put each offer fact in the text too. AI readers often skip alt text and images."))
    for line, block in parser.json_blocks:
        try:
            data = json.loads(block)
        except ValueError:
            findings.append((True, line, "JSON-LD is not valid JSON: Gmail ignores it."))
            continue
        if price_without_currency(data):
            findings.append((False, line, "JSON-LD has price without priceCurrency: Gmail needs both."))
    return findings


# Return the text that an AI reader or a reader with images off gets.
def reader_view(path: Path) -> str:
    parser = EmailParser()
    parser.feed(path.read_bytes().decode("utf-8", errors="replace"))
    parser.close()
    lines = (re.sub(r"\s+", " ", line).strip() for line in "".join(parser.text).split("\n"))
    return "\n".join(line for line in lines if line)


# Check one email file. Return the findings: (failed, line, message).
def check_file(path: Path, marketing: bool) -> list[tuple[bool, int, str]]:
    raw = path.read_bytes()
    parser = EmailParser()
    parser.feed(raw.decode("utf-8", errors="replace"))
    parser.close()
    findings = list(parser.findings) + check_ai_readers(parser)
    size = len(raw)
    if size > CLIP_BYTES:
        findings.append((True, 1, f"size {size // 1000} KB: Gmail cuts off a message over about 102 KB."))
    elif size > WARN_BYTES:
        findings.append((False, 1, f"size {size // 1000} KB: keep the email under {WARN_BYTES // 1000} KB. Tracking links make it larger."))
    seen = set()
    for line, css in parser.styles:
        for pattern, message in CSS_PATTERNS:
            if pattern.search(css) and message not in seen:
                seen.add(message)
                findings.append((False, line, message))
    for line, css in parser.style_blocks:
        if re.search(r"[^{}@]+\{[^{}]*:[^{}]*\}", outside_media(css)) and parser.inline_count < 3:
            findings.append((False, line, "CSS is in a <style> block and not inlined. Some email apps remove <style>. Run an inliner."))
            break
    for failed, message in ((not parser.lang, "no lang attribute on <html>."), (not parser.charset, "no character set in a <meta> tag."),
                            (not parser.title, "no <title>.")):
        if failed:
            findings.append((False, 1, message))
    if marketing and not any(UNSUBSCRIBE.search(href) for href in parser.links):
        findings.append((True, 1, "marketing email without an unsubscribe link, such as %unsubscribe_url%."))
    return sorted(findings, key=lambda finding: finding[1])


def main() -> int:
    """Checks each file and prints the findings."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--marketing", action="store_true", help="the email goes to a list; it needs an unsubscribe link")
    parser.add_argument("--text", action="store_true", help="print the reader's text view, and do not check")
    args = parser.parse_args()
    missing = [path for path in args.files if not path.is_file()]
    if missing:
        print(f"EMAIL CHECK: no file {missing[0]}", file=sys.stderr)
        return 2
    if args.text:
        for path in args.files:
            print(reader_view(path))
        return 0
    failures = warnings = 0
    for path in args.files:
        for failed, line, message in check_file(path, args.marketing):
            print(f"{'FAIL' if failed else 'WARN'} {path}:{line}: {message}", file=sys.stderr)
            failures += failed
            warnings += not failed
    print(f"EMAIL CHECK: {len(args.files)} files; {failures} failures; {warnings} warnings.")
    print("Not checked: how each email app shows the email. Send a test to the apps in references/testing.md.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
