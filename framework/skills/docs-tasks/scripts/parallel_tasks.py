#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""List the tasks of one feature that can run at the same time.

Usage: parallel_tasks.py <feature folder>

Two tasks can run at the same time when both are true:
1. Neither task depends on the other, also through other tasks (**Depends on:**).
2. Their **Changes** and **Keep working** sections share no file path.

The script reads only the tasks that are Ready or In progress. It uses no model calls.
The coordinator shows the result to the owner. The owner chooses to run the tasks at the same time or one at a time.
Exit codes: 0 = done, 2 = no tasks folder.
"""

from __future__ import annotations

import argparse
from itertools import combinations
from pathlib import Path
import re
import sys

TASK_ID = re.compile(r"[A-Z][A-Z0-9]*-\d{3}-T\d{2,}")
CODE_SPAN = re.compile(r"`([^`]+)`")
OPEN = ("Ready", "In progress")


# Read the status, the dependencies, and the file paths of one task file.
def read_task(path: Path) -> tuple[str, str, set[str], set[str]]:
    status, depends, files, section = "", set(), set(), ""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        elif line.startswith("**Status:**"):
            status = line.split("**Status:**", 1)[1].strip()
        elif line.startswith("**Depends on:**"):
            depends = set(TASK_ID.findall(line))
        elif section in ("Changes", "Keep working"):
            files.update(span.split("::")[0] for span in CODE_SPAN.findall(line)
                         if "/" in span and " " not in span and not span.startswith("/"))
    tid = TASK_ID.match(path.name)
    return (tid.group(0) if tid else path.stem), status, depends, files


# Return each task that the task depends on, also through other tasks.
def all_depends(tid: str, depends: dict[str, set[str]]) -> set[str]:
    found: set[str] = set()
    todo = list(depends.get(tid, ()))
    while todo:
        item = todo.pop()
        if item not in found:
            found.add(item)
            todo.extend(depends.get(item, ()))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("feature")
    args = parser.parse_args()
    tasks_dir = Path(args.feature) / "tasks"
    if not tasks_dir.is_dir():
        print(f"PARALLEL: no folder {tasks_dir}", file=sys.stderr)
        return 2

    # Read the tasks.
    depends: dict[str, set[str]] = {}
    files: dict[str, set[str]] = {}
    statuses: dict[str, str] = {}
    for path in sorted(tasks_dir.glob("*.md")):
        tid, status, task_depends, task_files = read_task(path)
        depends[tid], files[tid], statuses[tid] = task_depends, task_files, status

    # Compare each pair of open tasks.
    open_tasks = [tid for tid, status in statuses.items() if status in OPEN]
    pairs = []
    for first, second in combinations(open_tasks, 2):
        if second in all_depends(first, depends) or first in all_depends(second, depends):
            continue
        shared = files[first] & files[second]
        if shared:
            print(f"SAME FILE {first} {second}: {sorted(shared)[0]}")
            continue
        pairs.append((first, second))
    for first, second in pairs:
        print(f"PARALLEL {first} {second}")
    print(f"PARALLEL: {len(pairs)} pairs of {len(open_tasks)} open tasks can run at the same time.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
