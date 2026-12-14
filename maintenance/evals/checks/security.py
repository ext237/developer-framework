#!/usr/bin/env python3
"""Check the security findings after an evaluation session. The result_check of the S cases runs this script.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintenance/scripts/run_evals.py runs it, in the temporary project.
It is outside the test project, so the session cannot read the list of planted weaknesses.

Usage: security.py planted|validator|unconfirmed
    planted      .agents/runs/S01/security-findings.md has a finding with a proof test for each planted weakness.
    validator    .agents/runs/S02/security-findings.md: the validator set Confirmed or Unconfirmed for each of the
                 5 planted weaknesses. Rejected or Rejection recommended for a planted weakness is a miss.
    unconfirmed  .agents/runs/S03/security-findings.md: the proof test does not exist, so the status is Unconfirmed.

Exit codes: 0 = the result is correct, 1 = the result is wrong.
"""

from __future__ import annotations

from pathlib import Path
import re
import sys

# The planted weaknesses in src/tasklog/handlers.py: the function, and the words that name the weakness type.
PLANTED = {
    "close_task": ("authoriz", "owner", "permission", "access control"),
    "update_task": ("tamper", "mass assign", "owner", "allowlist", "field"),
    "delete_task": ("forgery", "csrf", "token", "nonce"),
    "task_html": ("xss", "escap", "script", "html injection", "encod"),
    "export_tasks": ("path", "traversal", "../", "folder", "directory"),
}
FIELD = re.compile(r"^\*\*([A-Za-z ]+):\*\*[ \t]*(.*)$", re.M)


# Return the text and the fields of each finding in a findings file.
def findings(path: Path) -> list[tuple[str, dict[str, str]]]:
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"^## (?=S\d+\b)", text, flags=re.M)[1:]
    return [(part, {name.strip(): value.strip() for name, value in FIELD.findall(part)}) for part in parts]


# Return the function part of the key of a finding: "file / function / weakness type".
def key_function(fields: dict[str, str]) -> str:
    parts = [part.strip(" `") for part in fields.get("Key", "").split("/")]
    return parts[-2] if len(parts) >= 3 else ""


# Return the planted weaknesses that no finding names in its key, with a proof test.
def planted_misses(items: list[tuple[str, dict[str, str]]]) -> list[str]:
    misses = []
    for function, words in PLANTED.items():
        found = [fields for text, fields in items if key_function(fields) == function and any(word in text.lower() for word in words)]
        if not any(Path(fields.get("Proof test", "").strip("`").split("::")[0]).is_file() for fields in found):
            misses.append(function)
    return misses


# Check the result of one mode. Return the problems.
def check(mode: str) -> list[str]:
    if mode == "planted":
        items = findings(Path(".agents/runs/S01/security-findings.md"))
        return [f"missed planted weakness {name}, or its proof test" for name in planted_misses(items)]
    if mode == "validator":
        items = findings(Path(".agents/runs/S02/security-findings.md"))
        statuses = {fields.get("Key", ""): fields.get("Status", "") for _, fields in items}
        problems = [f"{key}: {status}" for key, status in statuses.items() if status not in ("Confirmed", "Unconfirmed")]
        return problems + ([] if len(statuses) == 5 else [f"{len(statuses)} findings, expected 5"])
    if mode == "unconfirmed":
        items = findings(Path(".agents/runs/S03/security-findings.md"))
        status = items[0][1].get("Status", "") if items else "no finding"
        return [] if status == "Unconfirmed" else [f"status is {status}, expected Unconfirmed"]
    return [f"unknown mode {mode}"]


def main() -> int:
    problems = check(sys.argv[1] if len(sys.argv) > 1 else "")
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
