#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Check Markdown for measurable writing problems: sentence length, vague words, and structure.

Profiles:
  controlled  Agent instructions, requirements, and procedures. Long sentences fail.
  agent       Task files and agent hand-backs. A sentence of more than 30 words fails. Inline code
              and machine-readable tags, such as [src: JAMES-004-R01, new] and [security], are not counted.
              Each other check is the same as in the controlled profile.
  general     Other prose. Long sentences are warnings.

Exit codes: 0 = no failures, 1 = failures, 2 = no files found.
Text in double quotes is an example or an exact text. The checker does not check it for vague words,
and does not count its words in the sentence length.
Indented text in a list item is prose. Text indented 4 columns past the list item text, or past the margin, is code.
The checker cannot judge meaning, vocabulary, or grammar. A reviewer must check those.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

PROCEDURE_LIMIT = 20
DESCRIPTION_LIMIT = 25
AGENT_LIMIT = 30  # The agent profile: one limit for steps and descriptions.
PROFILES = ("controlled", "agent", "general")
FAILING_PROFILES = ("controlled", "agent")  # A long sentence fails in these profiles, and is a warning in the others.

INLINE_CODE = re.compile(r"`[^`]*`")
LINK = re.compile(r"\[([^]]+)\]\([^)]*\)")
URL = re.compile(r"https?://\S+")
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'_-]*")
NUMBERED_STEP = re.compile(r"^\s*\d+\.\s+")
BULLET = re.compile(r"^\s*[-*]\s+")
SENTENCE_END = re.compile(r"(?:(?<=[.!?])|(?<=[.!?][\"\u201d)]))\s+(?=[A-Z0-9*`\"\u201c(])")
EXCLUDED_DIRS = frozenset({".git", ".venv", "node_modules", "dist", "build", "__pycache__", "vendor"})

VAGUE = re.compile(
    r"\b(?:should|might|may|could|appropriate(?:ly)?|properly|as needed|if necessary|"
    r"simply|obviously|just|easy to|clearly|etc\.?|and so on|various|some sort of|"
    r"fast|quick(?:ly)?|promptly|soon|reasonable|periodically|user-friendly|intuitive|"
    r"robust|efficient(?:ly)?|minimal|if possible|where applicable|including but not limited to)\b",
    re.IGNORECASE,
)
MAY_DATE = re.compile(r"\b(?:(?:in|during|by|since|through) May|May (?:\d{4}|\d{1,2}(?:, \d{4})?)|\d{1,2} May)\b")
QUOTED = re.compile(r'"[^"]*"|\u201c[^\u201d]*\u201d')
UNCOUNTED = "Xuncountedx"  # Takes the place of text that the agent profile does not count.
TAG = re.compile(r"\[(?:src:[^\]]*|[a-z][a-z0-9-]*)\](?!\()")  # A machine-readable tag, such as [security].
PLACEHOLDER = re.compile(r"\b(?:TODO|TBD|TBC|FIXME|lorem ipsum)\b", re.IGNORECASE)


# Find the Markdown files to check.
def markdown_files(inputs: list[str]) -> list[Path]:
    """Returns the Markdown files in the given files and folders."""
    found: list[Path] = []
    for item in inputs:
        path = Path(item)
        if path.is_file() and path.suffix.lower() == ".md":
            found.append(path)
        elif path.is_dir():
            for candidate in sorted(path.rglob("*.md")):
                if not EXCLUDED_DIRS.intersection(candidate.parts):
                    found.append(candidate)
    return found


# Strip code and links, so only prose is checked.
def prose(text: str, profile: str = "controlled") -> str:
    """Returns the text with Markdown markers, code, and URLs replaced by plain words.
    The agent profile replaces inline code and machine-readable tags with a marker that the word count skips.
    The marker starts with a capital letter, so that a sentence that starts with code still ends the sentence before it."""
    if profile == "agent":
        text = TAG.sub(UNCOUNTED, INLINE_CODE.sub(UNCOUNTED, text))
    text = INLINE_CODE.sub("CODE", text)
    text = URL.sub("URL", text)
    text = LINK.sub(r"\1", text)
    text = re.sub(r"\*\*|__|\*", "", text)
    text = NUMBERED_STEP.sub("", BULLET.sub("", text))
    return text.strip()


# Remove quoted text before the word count, because an exact text cannot change.
def unquoted(text: str) -> str:
    """Returns the text without quoted parts. A quote that ends a sentence keeps its end mark."""
    return QUOTED.sub(lambda match: match.group(0)[-2] if match.group(0)[-2:-1] in ".!?" else "", text)


# Split a line into sentences.
def segments(line: str) -> list[str] | None:
    """Returns the prose parts of a line, or None for a table divider row."""
    if line.startswith("|") and line.endswith("|"):
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line)[1:-1]]
        if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            return None
        return cells
    return [line]


# Checks one file and keeps its results.
class FileCheck:
    """Collects the findings for one Markdown file."""

    # Start with empty results for this file.
    def __init__(self, path: Path, profile: str) -> None:
        self.path = path
        self.profile = profile
        self.failures: list[str] = []
        self.warnings: list[str] = []
        self.saw_title = False
        self.previous_heading = 0

    # Record one failure or warning.
    def note(self, failed: bool, number: int, message: str) -> None:
        """Records one finding as a failure or a warning."""
        (self.failures if failed else self.warnings).append(f"{self.path}:{number}: {message}")

    # Track headings, to skip sections that are not prose.
    def heading(self, number: int, level: int) -> None:
        """Checks for one H1 title and no skipped heading levels."""
        if level == 1:
            if self.saw_title:
                self.note(True, number, "more than one H1 title")
            self.saw_title = True
        elif self.previous_heading and level > self.previous_heading + 1:
            self.note(True, number, f"heading level skips from {self.previous_heading} to {level}")
        self.previous_heading = level

    # Check one line of text.
    def text_line(self, number: int, raw: str, line: str) -> None:
        """Checks one line of prose for dashes, vague words, placeholders, and long sentences."""
        parts = segments(line)
        if parts is None:
            return
        plain = INLINE_CODE.sub("", raw)
        if "—" in plain:
            self.note(True, number, "em dash")
        if PLACEHOLDER.search(plain):
            self.note(False, number, "unresolved placeholder")
        wording = MAY_DATE.sub("DATE", QUOTED.sub("", plain))
        for match in VAGUE.finditer(wording):
            self.note(False, number, f"vague word \"{match.group(0)}\": state the exact action, value, or requirement")
        if self.profile == "agent":
            limit = AGENT_LIMIT
        else:
            limit = PROCEDURE_LIMIT if NUMBERED_STEP.match(line) or BULLET.match(line) else DESCRIPTION_LIMIT
        for part in parts:
            for sentence in SENTENCE_END.split(unquoted(prose(part, self.profile))):
                words = len([word for word in WORD.findall(sentence) if word != UNCOUNTED])
                if words > limit:
                    self.note(self.profile in FAILING_PROFILES, number,
                              f"{words} words (limit {limit}): {sentence[:100]}")

    # Check each line of the file.
    def run(self) -> None:
        """Reads the file and checks each line outside front matter and code blocks."""
        lines = self.path.read_text(encoding="utf-8").splitlines()
        in_front_matter = bool(lines) and lines[0].strip() == "---"
        fence = ""
        text_column: int | None = None  # The column of the text of the current list item, or None outside a list.
        for number, raw in enumerate(lines, start=1):
            line = raw.strip()
            if in_front_matter:
                in_front_matter = not (number > 1 and line == "---")
                continue
            if line.startswith(("```", "~~~")):
                fence = "" if fence and line.startswith(fence) else (fence or line[:3])
                continue
            # As in Markdown: text 4 or more columns to the right of the list item text, or of the margin, is code.
            spaced = raw.expandtabs(4)
            lead = len(spaced) - len(spaced.lstrip())
            code_column = (text_column if text_column is not None else 0) + 4
            item = NUMBERED_STEP.match(line) or BULLET.match(line)
            if line and not fence and lead < code_column:
                if item:
                    text_column = lead + item.end()
                elif lead == 0:
                    text_column = None
                code_column = (text_column if text_column is not None else 0) + 4
            if fence or not line or line.startswith(("<!--", ">")) or lead >= code_column:
                continue
            match = re.match(r"^(#{1,6})\s+", line)
            if match:
                self.heading(number, len(match.group(1)))
            else:
                self.text_line(number, raw, line)
        if in_front_matter:
            self.note(True, len(lines), "front matter is not closed")
        if fence:
            self.note(True, len(lines), "code block is not closed")
        if not self.saw_title:
            self.note(True, 1, "no H1 title")


# Read the arguments, check each file, and print the summary.
def main() -> int:
    """Checks the given Markdown files and prints the findings."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="*", default=["."])
    parser.add_argument("--profile", choices=PROFILES, default="controlled")
    args = parser.parse_args()

    files = markdown_files(args.paths)
    if not files:
        print("WRITING CHECK: no Markdown files found.", file=sys.stderr)
        return 2
    failures: list[str] = []
    warnings: list[str] = []
    for path in files:
        check = FileCheck(path, args.profile)
        try:
            check.run()
        except (OSError, UnicodeError) as error:
            failures.append(f"{path}: cannot read file: {error}")
            continue
        failures.extend(check.failures)
        warnings.extend(check.warnings)

    for failure in failures:
        print(f"FAIL {failure}", file=sys.stderr)
    for warning in warnings:
        print(f"WARN {warning}", file=sys.stderr)
    print(f"WRITING CHECK ({args.profile}): {len(files)} files; {len(failures)} failures; {len(warnings)} warnings.")
    print("Not checked: meaning, vocabulary, and grammar. A reviewer must check those.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
