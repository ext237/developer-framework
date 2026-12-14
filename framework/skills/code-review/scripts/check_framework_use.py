#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Find project files that use the framework folders. A project that ships does not include these folders.

Usage: check_framework_use.py [--root DIR]

The script checks the full project, not only a change. Use it on existing code, before a release, and in CI.
check_diff.py does the same checks on the lines of one change (CR14 and CR15).

    FU01 FAIL  A file in a framework folder that setup did not install. The file is not in the "installed"
               record of .agents/setup.json. Example: project code that an agent saved in .agents/skills/.
    FU02 FAIL  A project file that names a path in a framework folder. Example: an import, a <link>, or a
               comment that points to .agents/skills/ or .claude/skills/. Copy the asset into the project.

The framework files, and the tool settings that do not ship (CI files, .gitignore), can name the paths.
A project can tell the script to ignore some paths, with the owner's approval.
Put the glob patterns in .agents/check-diff.json: {"ignore": ["tools/**"]}.

Uses only the Python standard library. Run with Python 3.10 or later.
Exit codes: 0 = no FAIL results, 1 = one or more FAIL results, 2 = the project has no setup record.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

SETUP_RECORD = ".agents/setup.json"
CONFIG = ".agents/check-diff.json"
MAX_BYTES = 1_000_000

# The framework folders. Keep the same as check_diff.py.
FRAMEWORK_PATH = re.compile(r"(?<![\w.])\.(agents|claude|codex)/(skills|agents|hooks)\b")
SKILL_FOLDERS = (".agents/skills", ".claude/skills", ".claude/hooks")
AGENT_FOLDERS = {".claude/agents": ".md", ".codex/agents": ".toml"}
MODELS = ".agents/agents/models.json"
SOURCE_AGENTS = ".agents/agents"
HOOK_STATE = ".claude/hooks/state"

# Files that can name a framework path: the framework files, and the tool settings that do not ship.
REFERENCE_ALLOWED = (
    ".agents/**", ".claude/**", ".codex/**", "AGENTS.md", "CLAUDE.md", "docs/WORKING-WITH-AGENTS.md",
    ".github/**", ".gitlab-ci.yml", ".circleci/**", ".pre-commit-config.yaml", ".gitignore", ".gitattributes", ".vscode/**",
)
SKIP_FOLDERS = {".git", "node_modules", "vendor", "__pycache__", ".venv", "venv"}


# Return True when the path matches one of the glob patterns. A pattern without "/" matches the file name.
def path_matches(path: str, patterns: list[str] | tuple[str, ...]) -> bool:
    name = PurePosixPath(path).name
    return any(fnmatch.fnmatchcase(path if "/" in pattern else name, pattern) for pattern in patterns)


# Read the project's ignore patterns. A file that is missing or not valid JSON gives no patterns.
def read_ignore(root: Path) -> list[str]:
    try:
        patterns = json.loads((root / CONFIG).read_text(encoding="utf-8")).get("ignore", [])
    except (OSError, ValueError, AttributeError):
        return []
    return [pattern for pattern in patterns if isinstance(pattern, str)]


# Return each file below a folder, as a path from the project root. Skip a folder that is a link.
def files_below(root: Path, folder: str) -> list[str]:
    start = root / folder
    if not start.is_dir() or start.is_symlink():
        return []
    return sorted(path.relative_to(root).as_posix() for path in start.rglob("*")
                  if path.is_file() and not SKIP_FOLDERS.intersection(path.relative_to(root).parts))


# Return the names of the agent files that the agent builder can write: each role, and each tier copy of a role.
def built_agent_names(root: Path) -> set[str]:
    source = root / SOURCE_AGENTS
    roles = {path.name for path in source.iterdir() if (path / "AGENT.md").is_file()} if source.is_dir() else set()
    try:
        tiers = set(json.loads((root / MODELS).read_text(encoding="utf-8")).get("tiers", {}))
    except (OSError, ValueError, AttributeError):
        tiers = set()
    return roles | {f"{role}-{tier}" for role in roles for tier in tiers}


# FU01: return each file in a framework folder that setup did not install or build.
def unknown_framework_files(root: Path, installed: set[str]) -> list[str]:
    """Setup copies the skills and the hooks, and records each file. The agent builder writes one file for each
    role and tier copy, directly in the agent folder, with the file type of the runtime."""
    found = [path for folder in SKILL_FOLDERS for path in files_below(root, folder)
             if path not in installed and not path.startswith(HOOK_STATE + "/")]
    found += [path for path in files_below(root, SOURCE_AGENTS) if path not in installed]
    names = built_agent_names(root)
    for folder, suffix in AGENT_FOLDERS.items():
        for path in files_below(root, folder):
            relative = PurePosixPath(path)
            if relative.parent.as_posix() != folder or relative.suffix != suffix or relative.stem not in names:
                found.append(path)
    return found


# Return the project files to read for FU02: the files in Git and the new files that Git does not ignore.
def project_files(root: Path) -> list[str]:
    """Without Git, read each file below the root, except the framework folders and the package folders."""
    command = ["git", "-c", "core.quotePath=false", "ls-files", "--cached", "--others", "--exclude-standard"]
    try:
        listed = subprocess.run(command, cwd=root, capture_output=True, text=True, check=True).stdout.splitlines()
    except (OSError, subprocess.CalledProcessError):
        listed = [path.relative_to(root).as_posix() for path in root.rglob("*")
                  if path.is_file() and not SKIP_FOLDERS.intersection(path.relative_to(root).parts)]
    return sorted(path for path in listed
                  if (root / path).is_file() and not SKIP_FOLDERS.intersection(PurePosixPath(path).parts))


# FU02: return each line of a project file that names a path in a framework folder.
def framework_references(root: Path, paths: list[str]) -> list[tuple[str, int, str]]:
    found = []
    for path in paths:
        if path_matches(path, REFERENCE_ALLOWED):
            continue
        try:
            with open(root / path, "rb") as file:
                data = file.read(MAX_BYTES)
        except OSError:
            continue
        if b"\0" in data:
            continue
        for number, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), start=1):
            if FRAMEWORK_PATH.search(line):
                found.append((path, number, line.strip()[:120]))
    return found


# Read the arguments, run the checks, and print the results.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=".", help="the project root")
    root = Path(parser.parse_args().root).resolve()

    # Read the install record. Without it, the script cannot tell the framework files from project files.
    try:
        record = json.loads((root / SETUP_RECORD).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        print(f"FRAMEWORK USE: no install record in {SETUP_RECORD}. Run setup first.", file=sys.stderr)
        return 2
    installed = set(record.get("installed", {}).get("files", {}))
    ignore = read_ignore(root)

    # Run the two checks, and print one line for each result, then the summary.
    placed = [path for path in unknown_framework_files(root, installed) if not path_matches(path, ignore)]
    named = [item for item in framework_references(root, project_files(root)) if not path_matches(item[0], ignore)]
    for path in placed:
        print(f"FAIL FU01 {path}: File in a framework folder that setup did not install. Move it into the project.")
    for path, number, text in named:
        print(f"FAIL FU02 {path}:{number}: Path in a framework folder. The shipped project does not have it: {text}")
    print(f"FRAMEWORK USE: {len(placed)} files in framework folders; {len(named)} references to framework folders.")
    return 1 if placed or named else 0


if __name__ == "__main__":
    raise SystemExit(main())
