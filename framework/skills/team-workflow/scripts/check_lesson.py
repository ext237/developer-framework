#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Check a lesson file before an agent sends it to the framework repository.

Usage: check_lesson.py LESSON_FILE [--project DIR]

The lesson file is in .agents/lessons-outbox/. references/lessons.md gives its fields.
The project folder is the current folder when --project is not given.

The script checks two things:
1. Each field is present and not empty, the title has the 4 parts of the key,
   and the patch uses framework repository paths.
2. The text has no project details: the project code, the project name, the repository
   address, a path in the project, an email address, a web address of the project, a secret,
   or a term in .agents/private-terms.txt (one term on each line, optional).

Uses only the Python standard library. Run with Python 3.10 or later.
Exit codes: 0 = PASS, 1 = one or more FAIL results, 2 = the file cannot be read.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

FIELDS = ("What occurred", "Occurrences", "Framework version", "Patch", "Reason", "Evaluation case")
STAGES = ("Specification", "Build", "Review")
CAUSES = ("Missing rule", "Not loaded", "Ignored rule", "Unclear rule", "Wrong rule", "Missing input", "Needs a check")
# The patch can change only these folders of the framework repository.
FRAMEWORK_ROOTS = ("framework/", "setup/", "maintenance/", ".github/")
# The framework folders in a project. A path in these folders is not a project detail.
FRAMEWORK_FOLDERS = (".agents/", ".claude/", ".codex/")
SECRETS = (
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"xox[abpr]-[A-Za-z0-9-]{10,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*\S{6,}"),
)
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
URL = re.compile(r"https?://[^\s)>\]`\"']+")
PATH = re.compile(r"(?<![\w/.-])([\w.-]+/[\w./-]*[\w-])")
DIFF_FILE = re.compile(r"^(?:---|\+\+\+) (?:a/|b/)?(\S+)", re.M)
DIFF_WITH_CHANGE = re.compile(
    r"^--- \S+[^\n]*\n\+\+\+ \S+[^\n]*\n"
    r"@@ -\d+(?:,\d+)? \+\d+(?:,\d+)? @@[^\n]*\n"
    r"(?: [^\n]*\n)*[+-]",
    re.M,
)


# Split the lesson into its title and its fields. A field is a heading of level 2 or 3.
def read_fields(text: str) -> tuple[str, dict[str, str]]:
    """Returns the title without "Lesson: ", and the text of each field."""
    title = re.search(r"^# Lesson: (.+)$", text, re.M)
    fields: dict[str, str] = {}
    parts = re.split(r"^#{2,3} (.+)$", text, flags=re.M)
    for index in range(1, len(parts) - 1, 2):
        fields[parts[index].strip()] = parts[index + 1].strip()
    return (title.group(1).strip() if title else ""), fields


# Check the fields, the key, and the patch paths.
def check_form(title: str, fields: dict[str, str]) -> list[str]:
    problems = []
    parts = [part.strip() for part in title.split(" / ")] if title else []
    if len(parts) != 4:
        problems.append("title: give '# Lesson: <stage> / <cause> / <framework file> / <section heading>'")
    else:
        if parts[0] not in STAGES:
            problems.append(f"title: the stage must be one of {', '.join(STAGES)}")
        if parts[1] not in CAUSES:
            problems.append(f"title: the cause must be one of {', '.join(CAUSES)}. A 'No change needed' lesson is never sent")
        if not parts[2].startswith(FRAMEWORK_ROOTS):
            problems.append("title: give the framework file by its path in the framework repository")
    for name in FIELDS:
        value = fields.get(name, "")
        if not value or re.fullmatch(r"\[.*\]", value, re.S):
            problems.append(f"{name}: the field is missing or empty")
    patch = fields.get("Patch", "")
    if not DIFF_WITH_CHANGE.search(patch):
        problems.append("Patch: give a unified diff with file headers, a hunk, and a change")
    for path in DIFF_FILE.findall(patch):
        if path != "/dev/null" and not path.startswith(FRAMEWORK_ROOTS):
            problems.append(f"Patch: {path} is not a framework repository path")
    return problems


# Read the project details that must not leave the project.
def private_terms(project: Path) -> list[str]:
    """The project code and name, the Git remote address and its owner/name, and the optional terms file."""
    terms = []
    setup = project / ".agents" / "setup.json"
    if setup.is_file():
        try:
            answers = json.loads(setup.read_text(encoding="utf-8")).get("answers", {})
        except json.JSONDecodeError:
            answers = {}
        terms += [answers.get("project_code", ""), answers.get("project_name", "")]
    remote = subprocess.run(["git", "remote", "get-url", "origin"], cwd=project, capture_output=True, text=True, check=False)
    address = remote.stdout.strip() if remote.returncode == 0 else ""
    if address:
        terms.append(address)
        name = re.search(r"[:/]([\w.-]+/[\w.-]+?)(?:\.git)?$", address)
        if name:
            terms.append(name.group(1))
    extra = project / ".agents" / "private-terms.txt"
    if extra.is_file():
        terms += extra.read_text(encoding="utf-8").splitlines()
    return [term.strip() for term in terms if len(term.strip()) >= 3]


# Return the framework repository address, from the source field of an installed skill.
def framework_address(project: Path) -> str:
    for skill in sorted(project.glob(".agents/skills/*/SKILL.md")):
        found = re.search(r'^\s*source:\s*"?([^"\s]+)"?', skill.read_text(encoding="utf-8"), re.M)
        if found:
            return found.group(1).rstrip("/")
    return ""


# Find the project details in the text.
def check_privacy(text: str, project: Path) -> list[str]:
    problems = []
    for term in private_terms(project):
        if re.search(rf"(?<![\w-]){re.escape(term)}(?![\w-])", text, re.I):
            problems.append(f"project detail: remove '{term}'")
    for pattern in SECRETS:
        if pattern.search(text):
            problems.append(f"secret: remove the text that matches {pattern.pattern}")
    for email in EMAIL.findall(text):
        problems.append(f"email address: remove '{email}'")
    allowed = framework_address(project)
    for address in URL.findall(text):
        if not (allowed and address.startswith(allowed)):
            problems.append(f"web address: remove '{address}'. Only the framework repository address is allowed")
    for path in set(PATH.findall(text)):
        clean = path.rstrip(".")
        if clean.startswith(FRAMEWORK_ROOTS + FRAMEWORK_FOLDERS) or clean.startswith(("a/", "b/")):
            continue
        if (project / clean).exists():
            problems.append(f"project path: remove '{clean}'")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("lesson")
    parser.add_argument("--project", default=".")
    args = parser.parse_args()
    try:
        text = Path(args.lesson).read_text(encoding="utf-8")
    except OSError as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 2
    title, fields = read_fields(text)
    problems = check_form(title, fields) + check_privacy(text, Path(args.project).resolve())
    for problem in problems:
        print(f"FAIL {problem}")
    print("LESSON CHECK: PASS" if not problems else f"LESSON CHECK: {len(problems)} failures. Do not send the lesson.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
