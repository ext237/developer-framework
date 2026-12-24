#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""List tasks that can run at the same time.

Usage: parallel_tasks.py <feature folder, milestone folder, or docs/milestones>

Two tasks can run at the same time when both are true:
1. Neither task depends on the other, also through other tasks (**Depends on:**).
2. Their **Changes** and **Keep working** sections share no file path.

Only Ready or In progress tasks are candidates. The script reads the task maps and task files for dependency links.
The coordinator chooses to run the tasks at the same time or one at a time, and tells the owner.
Exit codes: 0 = done, 2 = no tasks folder.
"""

from __future__ import annotations

import argparse
from itertools import combinations
from pathlib import Path
import re
import sys

# The installed scripts run with -I, so add their directory for the shared map reader.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_tasks import read_map

TASK_ID = re.compile(r"[A-Z][A-Z0-9]*-\d{3}-T\d{2,}")
CODE_SPAN = re.compile(r"`([^`]+)`")
OPEN = ("Ready", "In progress")
ROOT_BUILD_FILES = {"Package.swift", "Cargo.toml", "go.mod", "go.sum", "pyproject.toml",
                    "package.json", "composer.json", "Makefile", "CMakeLists.txt"}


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
            for span in CODE_SPAN.findall(line):
                candidate = span.split("::", 1)[0].replace("\\", "/")
                if " " not in candidate and not candidate.startswith("/") and "://" not in candidate:
                    relative = Path(candidate).as_posix()
                    if "/" in relative or relative in ROOT_BUILD_FILES:
                        files.add(relative)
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
    folder = Path(args.feature)
    all_features = folder.name == "milestones" or folder.name.startswith("milestone-")
    tasks_dir = folder / "tasks"
    if not (folder if all_features else tasks_dir).is_dir():
        print(f"PARALLEL: no folder {folder if all_features else tasks_dir}", file=sys.stderr)
        return 2

    features_root = folder if all_features else folder.parent
    if folder.name == "milestones":
        task_paths = features_root.glob("milestone-[0-9]*/*/tasks/*.md")
        map_paths = features_root.glob("milestone-[0-9]*/*/*-TASKS.md")
    elif all_features or features_root.name.startswith("milestone-"):
        task_paths = features_root.glob("*/tasks/*.md")
        map_paths = features_root.glob("*/*-TASKS.md")
    else:
        task_paths = tasks_dir.glob("*.md")
        map_paths = folder.glob("*-TASKS.md")

    depends: dict[str, set[str]] = {}
    for path in sorted(map_paths):
        for task_id, prerequisites in read_map(path).items():
            depends.setdefault(task_id, set()).update(prerequisites)
    files: dict[str, set[str]] = {}
    open_tasks = []
    for path in sorted(task_paths):
        tid, status, task_depends, task_files = read_task(path)
        depends.setdefault(tid, set()).update(task_depends)
        files[tid] = task_files
        if status in OPEN and (all_features or path.parent == tasks_dir):
            open_tasks.append(tid)

    chains = {tid: all_depends(tid, depends) for tid in open_tasks}
    pairs = []
    for first, second in combinations(open_tasks, 2):
        if second in chains[first] or first in chains[second]:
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
