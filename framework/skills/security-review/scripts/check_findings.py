#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Check a security findings file before the hand-back: each finding has its proof, and each status has its evidence.

Usage: check_findings.py FILE [--root DIR]

FILE is .agents/runs/<task ID>/security-findings.md, from assets/security-findings-template.md.
references/validation.md gives the rules. The script checks:
    - each finding has each field, with a value that is not a placeholder in [square brackets];
    - the status is one of the 7 statuses;
    - the file in Place exists, and has the line; the file of the proof test exists;
    - the key has 3 parts: the file, the function, and the weakness type;
    - a Rejected or Rejection recommended finding has evidence;
    - a Rejected finding that is Blocking, Critical, or High has the owner's decision;
    - a Fixed finding has the commit where the proof test passes.

Uses only the Python standard library. Run with Python 3.10 or later.
Exit codes: 0 = no problems, 1 = one or more problems, 2 = the file cannot be read.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

FIELDS = ("Severity", "Impact", "Place", "Attacker", "Trust boundary", "Proof test", "Fails on", "Proposed fix", "Key", "Status")
STATUSES = ("Reported", "Confirmed", "Unconfirmed", "Rejection recommended", "Rejected", "Disputed", "Fixed")
SEVERITIES = ("Blocking", "Major", "Minor", "Advisory")
IMPACTS = ("Critical", "High", "Medium", "Low")
EMPTY = ("", "none", "not validated")
HEADING = re.compile(r"^## (S\d+)\b.*$", re.M)
FIELD = re.compile(r"^\*\*([A-Za-z ]+):\*\*[ \t]*(.*)$", re.M)
PLACE = re.compile(r"^`?([^`:]+):(\d+)`?$")


# Return each finding: its ID and its fields.
def read_findings(text: str) -> list[tuple[str, dict[str, str]]]:
    """A finding starts at a heading such as "## S1 Name", and ends at the next level-2 heading."""
    findings = []
    for match in HEADING.finditer(text):
        rest = text[match.end():]
        end = re.search(r"^## ", rest, re.M)
        body = rest[:end.start()] if end else rest
        findings.append((match.group(1), {name.strip(): value.strip() for name, value in FIELD.findall(body)}))
    return findings


# Return True when a value is missing, empty, or still a placeholder from the template.
def missing(value: str | None) -> bool:
    return value is None or value.strip("` ").lower() in EMPTY or value.startswith("[")


# Return the problems of the Place and Proof test fields: the files must exist in the project.
def path_problems(finding: str, fields: dict[str, str], root: Path) -> list[str]:
    """A missing field is already a problem, so this function skips it."""
    problems = []
    if not missing(fields.get("Place")):
        place = PLACE.match(fields["Place"])
        if not place:
            problems.append(f"{finding}: Place must be `file:line`")
        elif not (root / place.group(1)).is_file():
            problems.append(f"{finding}: Place file {place.group(1)} does not exist")
        elif int(place.group(2)) > len((root / place.group(1)).read_text(encoding="utf-8", errors="replace").splitlines()):
            problems.append(f"{finding}: Place line {place.group(2)} is after the end of {place.group(1)}")
    test_file = fields.get("Proof test", "").strip("`").split("::")[0]
    if not missing(test_file) and not (root / test_file).is_file():
        problems.append(f"{finding}: Proof test file {test_file} does not exist")
    return problems


# Return the problems of the status: each status needs its own evidence.
def status_problems(finding: str, fields: dict[str, str]) -> list[str]:
    status = fields.get("Status", "")
    problems = [] if status in STATUSES else [f"{finding}: Status must be one of {', '.join(STATUSES)}"]
    if status in ("Rejected", "Rejection recommended") and missing(fields.get("Evidence")):
        problems.append(f"{finding}: {status} needs Evidence: a test or the line that stops the attack")
    high = fields.get("Severity") == "Blocking" or fields.get("Impact") in ("Critical", "High")
    if status == "Rejected" and high and missing(fields.get("Owner decision")):
        problems.append(f"{finding}: only the owner rejects a Blocking, Critical, or High finding. Use Rejection recommended")
    if status == "Fixed" and missing(fields.get("Passes on")):
        problems.append(f"{finding}: Fixed needs Passes on: the commit where the proof test passes")
    return problems


# Return each problem of one finding.
def finding_problems(finding: str, fields: dict[str, str], root: Path) -> list[str]:
    problems = [f"{finding}: no {name}" for name in FIELDS if missing(fields.get(name))]
    if fields.get("Severity") not in SEVERITIES:
        problems.append(f"{finding}: Severity must be one of {', '.join(SEVERITIES)}")
    if fields.get("Impact") not in IMPACTS:
        problems.append(f"{finding}: Impact must be one of {', '.join(IMPACTS)}")
    if len([part for part in fields.get("Key", "").strip("`").split(" / ") if part.strip()]) != 3:
        problems.append(f"{finding}: Key must have 3 parts: file / function / weakness type")
    return problems + path_problems(finding, fields, root) + status_problems(finding, fields)


# Read the arguments, check the file, and print the results.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", type=Path)
    parser.add_argument("--root", default=".", help="the project root, for the paths in Place and Proof test")
    args = parser.parse_args()
    try:
        text = args.file.read_text(encoding="utf-8")
    except OSError as error:
        print(f"FINDINGS: cannot read {args.file}: {error}", file=sys.stderr)
        return 2
    findings = read_findings(text)
    problems = [problem for finding, fields in findings for problem in finding_problems(finding, fields, Path(args.root))]
    for problem in problems:
        print(f"FAIL {problem}")
    print(f"FINDINGS: {len(findings)} findings; {len(problems)} problems.")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
