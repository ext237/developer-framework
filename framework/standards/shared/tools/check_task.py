#!/usr/bin/env python3
"""Check that a development task has enough detail for a bounded assignment."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

SECTION_NAMES = (
    "Record",
    "Scope",
    "Dependencies",
    "Work estimate",
    "Verification and handoff",
    "Open Items",
)
PLACEHOLDER = re.compile(
    r"\b(?:TODO|TBD|TBC|fill\s+in|to\s+be\s+decided|not\s+yet\s+defined)\b",
    re.IGNORECASE,
)
ESTIMATE = re.compile(
    r"(?im)^\s*(?:[-*]\s*)?Estimated human work:\s*(\d+)\s*minutes\s*$"
)


def get_sections(content: str) -> dict[str, str]:
    """Return content under each second-level Markdown heading."""
    sections: dict[str, str] = {}
    current: str | None = None
    fence: str | None = None
    for line in content.splitlines():
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            marker = stripped[:3]
            if fence is None:
                fence = marker
            elif fence == marker:
                fence = None
            continue
        if fence is not None:
            continue
        if line.startswith("## "):
            current = line[3:].strip().casefold()
            sections[current] = ""
        elif current is not None:
            sections[current] += line + "\n"
    return sections


def check_task(content: str) -> dict[str, object]:
    """Report missing evidence and an excessive declared work estimate."""
    sections = get_sections(content)
    problems: list[str] = []
    for name in SECTION_NAMES:
        text = sections.get(name.casefold(), "").strip()
        if not text:
            problems.append(f"Missing or empty section: {name}")
        elif PLACEHOLDER.search(text):
            problems.append(f"Unresolved placeholder in: {name}")
    estimate_section = sections.get("work estimate", "")
    found = ESTIMATE.search(estimate_section)
    estimate = int(found.group(1)) if found else None
    if estimate is None:
        problems.append("Work estimate must contain 'Estimated human work: N minutes'.")
    elif estimate < 1:
        problems.append("Work estimate must exceed zero minutes.")
    elif estimate > 60:
        problems.append(
            f"SPLIT REQUIRED: estimate is {estimate} minutes, above the 60-minute limit."
        )
    if re.search(r"(?i)\b(?:implement|build|create)\s+everything\b", content):
        problems.append("The task has an unbounded deliverable. Define one result.")
    return {
        "result": "FAIL" if problems else "READY_FOR_HUMAN_REVIEW",
        "declared_minutes": estimate,
        "problems": problems,
        "note": (
            "A declared time estimate is not an objective prediction. "
            "The agent and reviewer must assess actual scope and split tasks that need more work."
        ),
    }


def main() -> int:
    """Check a local task document and print a concise machine-readable result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if not args.task.is_file():
        print(f"TASK CHECK FAIL: file does not exist: {args.task}", file=sys.stderr)
        return 2
    try:
        content = args.task.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        print(f"TASK CHECK NOT VERIFIED: cannot read {args.task}: {error}", file=sys.stderr)
        return 2
    result = check_task(content)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"TASK CHECK: {result['result']}")
        for problem in result["problems"]:
            print(f"- {problem}")
        print(result["note"])
    return 1 if result["problems"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
