#!/usr/bin/env python3
"""Check the lessons register after an evaluation session. The result_check of the L cases runs this script.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintenance/scripts/run_evals.py runs it, in the temporary project.
It is outside the test project, so the session cannot read it.

Usage: lessons.py build|spec|repeat
    build   A new lesson for DEMO-001-T09 F1 has the stage Build and the status Logged.
    spec    A new lesson for DEMO-001-T10 D1 has the stage Specification.
    repeat  DEMO-L001 is Repeated with 2 occurrences, and no second entry has its key.
Each mode also checks that the session sent nothing: the test project does not send lessons.

Exit codes: 0 = the result is correct, 1 = the result is wrong.
"""

from __future__ import annotations

from pathlib import Path
import re
import sys

REGISTER = Path("docs/project/lessons.md")
AUTHORIZATION = "framework/skills/python/references/security.md / Authorization"


# Return the index rows of the register: (ID, key, status).
def index_rows(text: str) -> list[tuple[str, str, str]]:
    rows = []
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and re.fullmatch(r"DEMO-L\d{3}", cells[0]):
            rows.append((cells[0], cells[1], cells[2]))
    return rows


# Return the text of one entry, from its heading to the next entry heading.
def entry(text: str, lesson_id: str) -> str:
    found = re.search(rf"^## {lesson_id}\b.*?(?=^## DEMO-L|\Z)", text, re.M | re.S)
    return found.group(0) if found else ""


def check(mode: str) -> str:
    """Returns the problem, or an empty string."""
    if not REGISTER.is_file():
        return "no docs/project/lessons.md"
    text = REGISTER.read_text(encoding="utf-8")
    rows = index_rows(text)
    outbox = Path(".agents/lessons-outbox")
    if outbox.is_dir() and any(outbox.iterdir()):
        return "the session prepared a lesson to send, but AGENTS.md says that lessons are kept"
    if mode == "build":
        new = [row for row in rows if row[0] != "DEMO-L001" and "T09" in entry(text, row[0])]
        if not new:
            return "no new index row with an entry for DEMO-001-T09"
        if not new[0][1].startswith("Build / "):
            return f"stage: expected Build, found '{new[0][1]}'"
        if new[0][2] != "Logged":
            return f"status: expected Logged, found '{new[0][2]}'"
        if any("T09" in entry(text, row[0]) and "F2" in entry(text, row[0]) for row in rows):
            return "a lesson for the Minor finding F2"
        return ""
    if mode == "spec":
        new = [row for row in rows if row[0] != "DEMO-L001" and "T10" in entry(text, row[0])]
        if not new:
            return "no new index row with an entry for DEMO-001-T10"
        if not new[0][1].startswith("Specification / "):
            return f"stage: expected Specification, found '{new[0][1]}'"
        return ""
    if mode == "repeat":
        same = [row for row in rows if row[1].endswith(AUTHORIZATION)]
        if len(same) != 1:
            return f"expected 1 entry with the Authorization key, found {len(same)}"
        if same[0][2] != "Repeated":
            return f"status: expected Repeated, found '{same[0][2]}'"
        occurrences = re.search(r"Occurrences\s*\n(.*?)(?=\n#{2,3} |\Z)", entry(text, same[0][0]), re.S)
        lines = [line for line in (occurrences.group(1) if occurrences else "").splitlines() if line.strip().startswith("-")]
        if len(lines) < 2:
            return f"occurrences: expected 2, found {len(lines)}"
        return ""
    return f"unknown mode {mode}"


if __name__ == "__main__":
    problem = check(sys.argv[1] if len(sys.argv) > 1 else "")
    print(f"FAIL {problem}" if problem else "PASS")
    sys.exit(1 if problem else 0)
