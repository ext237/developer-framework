#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Run each framework document checker that applies, and print one summary.

Usage: check_docs.py [FILE ...] [--root DIR] [--docs DIR] [--changed | --since REF | --staged]
                     [--expect KEYS] [--strict]

With no file and no option, the script does a full check of the documents.
With files, --changed, --since, or --staged, it checks the changed documents only:
  FILE ...   the given files.
  --changed  the files that Git shows as changed or new in the working folder.
  --since    the files changed since REF, such as main, and the changes in the working folder.
  --staged   the staged files. The pre-commit hook uses it.

The script runs the checkers of the installed skills. It does not copy their rules:
  Repository documents  docs-repository/scripts/check_repo_docs.py
  Feature documents     docs-features/scripts/check_feature_docs.py
  Project spec          docs-features/scripts/check_project_spec.py
  Task files            docs-tasks/scripts/check_tasks.py
  Writing               asd-ste100/scripts/check_writing.py, with the profile for each file
The feature, project, and task checkers always read the whole docs folder, also for changed files.
So the links between documents are checked each time. With files or --changed, they run when a changed file
is in their folders. With --since or --staged, they run each time, because a code change can break a path
that a task names.

Writing profiles:
  agent       task files in docs/milestones/ and agent handoffs and hand-backs in .agents/runs/.
  controlled  each other Markdown file. The pre-push check used this profile for each Markdown file before
              the agent profile, so no file gets a weaker check. Use the writing checker with --profile general
              by hand for other prose.
A check of changed files reads each changed Markdown file. A full check does not read the framework folders
(.agents/skills/, .agents/agents/, .claude/, .codex/) or the package and build folders, such as node_modules/.

--expect and --strict go to the repository documents checker. --strict counts its warnings as failures.

A checker that is not installed is NOT RUN. NOT RUN is not a pass.
Exit codes: 0 = no failures, 1 = one or more failures, 2 = the root is not a folder, or Git failed.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from fnmatch import fnmatchcase
from pathlib import Path
import subprocess
import sys

SKILLS = Path(__file__).resolve().parents[2]  # The installed skills folder, such as .agents/skills.
TIMEOUT = 120
FRAMEWORK = (".agents/skills/", ".agents/agents/", ".claude/", ".codex/")
SKIPPED_PARTS = frozenset({".git", ".venv", "node_modules", "dist", "build", "__pycache__", "vendor"})
# Generated Markdown that the writing check never reads: the built chat skills of the framework repository,
# and the warnings file of the merge checks, which quotes the text of each warning.
GENERATED = ("framework/chat-skills/", ".agents/warnings.md")
REPOSITORY_DOCS = ("README.md", "LICENSE", "INSTALL.md", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md",
                   "THIRD_PARTY_NOTICES.md", "docs/user-guide/*", "docs/administration/*", "docs/api/*")
AGENT_FILES = ("docs/milestones/*/*/tasks/*.md", ".agents/runs/*/hand-back*.md", ".agents/runs/*/handoff*.md")


@dataclass
class Result:
    """The result of one checker."""

    name: str
    status: str  # PASS, FAIL, or NOT RUN.
    detail: str = ""
    lines: list[str] = field(default_factory=list)  # The FAIL and WARN lines of the checker.


# Return True when the path matches one of the patterns. A "*" in a pattern also matches a "/".
def matches(path: str, patterns: tuple[str, ...]) -> bool:
    return any(fnmatchcase(path, pattern) for pattern in patterns)


# Return the writing profile of one Markdown file. See "Writing profiles" in the module text.
def writing_profile(path: str) -> str:
    return "agent" if matches(path, AGENT_FILES) else "controlled"


# Run Git in the root folder, and return the file names that it prints.
def git_files(root: Path, *arguments: str) -> list[str]:
    result = subprocess.run(["git", *arguments], cwd=root, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"git {' '.join(arguments)} failed")
    return [line for line in result.stdout.splitlines() if line]


# Return the changed files, relative to the root, with "/" between folders.
def changed_files(root: Path, args: argparse.Namespace) -> list[str]:
    """Deleted files are left out: nothing is left to check in them."""
    if args.staged:
        return git_files(root, "diff", "--cached", "--name-only", "--diff-filter=ACMR")
    if args.changed or args.since:
        found = git_files(root, "diff", "--name-only", "--diff-filter=ACMR", "HEAD")
        found += git_files(root, "ls-files", "--others", "--exclude-standard")
        if args.since:
            found += git_files(root, "diff", "--name-only", "--diff-filter=ACMR", f"{args.since}...HEAD")
        return sorted(set(found))
    files = []
    for name in args.files:
        path = Path(name) if Path(name).is_absolute() else Path.cwd() / name
        try:
            files.append(path.resolve().relative_to(root.resolve()).as_posix())
        except ValueError:
            files.append(Path(name).as_posix())
    return sorted(set(files))


# Return True for a file in a generated or tool folder, which the writing check does not read.
def skipped(relative: str) -> bool:
    return relative.startswith(GENERATED) or bool(SKIPPED_PARTS.intersection(relative.split("/")))


# Return every Markdown file under the root that the writing check reads in a full check.
def all_markdown(root: Path) -> list[str]:
    found = []
    for path in sorted(root.rglob("*.md")):
        relative = path.relative_to(root).as_posix()
        if not relative.startswith(FRAMEWORK) and not skipped(relative):
            found.append(relative)
    return found


# Run one checker script with this Python, and keep its FAIL and WARN lines.
def run_checker(name: str, script: str, arguments: list[str], root: Path) -> Result:
    path = SKILLS / script
    if not path.is_file():
        return Result(name, "NOT RUN", f"the checker {script} is not installed")
    try:
        done = subprocess.run([sys.executable, "-I", str(path), *arguments], cwd=root,
                              capture_output=True, text=True, timeout=TIMEOUT, check=False)
    except subprocess.TimeoutExpired:
        return Result(name, "FAIL", f"the checker did not end in {TIMEOUT} seconds")
    output = (done.stdout + done.stderr).splitlines()
    lines = [line for line in output if line.startswith(("FAIL ", "WARN "))]
    summary = next((line for line in reversed(output) if ":" in line and not line.startswith(("FAIL ", "WARN ", "Not checked"))), "")
    if done.returncode == 0:
        return Result(name, "PASS", summary, lines)
    if done.returncode == 1:
        return Result(name, "FAIL", summary, lines)
    return Result(name, "FAIL", f"exit code {done.returncode}: {output[-1] if output else 'no output'}", lines)


# Choose and run each checker that applies.
def run_all(root: Path, docs: Path, files: list[str] | None, args: argparse.Namespace) -> list[Result]:
    """files is None for a full check. Each checker runs in the root folder, with paths relative to it."""
    results: list[Result] = []
    docs_name = docs.relative_to(root).as_posix() if docs.is_relative_to(root) else docs.as_posix()

    # Return True for a full check, a Git comparison, or when a changed file is under one of the prefixes.
    def touched(*prefixes: str) -> bool:
        return files is None or bool(args.since or args.staged) or any(name == prefix or name.startswith(prefix + "/") for name in files for prefix in prefixes)

    # Repository documents: each full check, and each change to a repository document or a Git comparison.
    if files is None or args.since or args.staged or any(matches(name, REPOSITORY_DOCS) for name in files):
        options = ["."]
        options += ["--since", args.since] if args.since else ["--staged"] if args.staged else []
        options += ["--expect", args.expect] if args.expect else []
        options += ["--strict"] if args.strict else []
        results.append(run_checker("Repository documents", "docs-repository/scripts/check_repo_docs.py", options, root))

    # Feature documents and task files read the whole docs folder, so links between documents are checked.
    milestones = f"{docs_name}/milestones"
    has_features = (docs / "milestones").is_dir()
    if has_features and touched(milestones, f"{docs_name}/README.md"):
        results.append(run_checker("Feature documents", "docs-features/scripts/check_feature_docs.py", [docs_name], root))
    if has_features and touched(milestones):
        results.append(run_checker("Task files", "docs-tasks/scripts/check_tasks.py", [docs_name, "--root", "."], root))

    # The project spec links to the feature specs, the index, and the intake files.
    if (docs / "project" / "PROJECT.md").is_file() and touched(f"{docs_name}/project", milestones, f"{docs_name}/intake",
                                                               f"{docs_name}/README.md"):
        results.append(run_checker("Project spec", "docs-features/scripts/check_project_spec.py", [docs_name], root))

    # Writing: one run for each profile, on the Markdown files of that profile.
    names = all_markdown(root) if files is None else [
        name for name in files if name.lower().endswith(".md") and (root / name).is_file() and not skipped(name)]
    groups: dict[str, list[str]] = {}
    for name in names:
        groups.setdefault(writing_profile(name), []).append(name)
    for profile in ("agent", "controlled"):
        if groups.get(profile):
            results.append(run_checker(f"Writing ({profile})", "asd-ste100/scripts/check_writing.py",
                                       ["--profile", profile, *groups[profile]], root))
    return results


# Read the arguments, run the checkers, and print one summary.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", help="changed files to check")
    parser.add_argument("--root", type=Path, default=Path("."), help="the repository root folder")
    parser.add_argument("--docs", type=Path, help="the docs folder; the default is <root>/docs")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--changed", action="store_true", help="check the files that Git shows as changed or new")
    mode.add_argument("--since", help="check the files changed since this Git ref, such as main")
    mode.add_argument("--staged", action="store_true", help="check the staged files, for a pre-commit hook")
    parser.add_argument("--expect", default="", help="for the repository documents checker: the documents that the project needs")
    parser.add_argument("--strict", action="store_true", help="count the repository documents warnings as failures")
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        print(f"DOCS CHECK: {args.root} is not a folder.", file=sys.stderr)
        return 2
    if args.files and (args.changed or args.since or args.staged):
        parser.error("give files, or one of --changed, --since, and --staged, not both")
    docs = (args.docs or root / "docs").resolve()

    # A full check has no file list. A check of changes has a list, which can be empty.
    full = not (args.files or args.changed or args.since or args.staged)
    try:
        files = None if full else changed_files(root, args)
    except RuntimeError as error:
        print(f"DOCS CHECK: {error}", file=sys.stderr)
        return 2
    results = run_all(root, docs, files, args)

    # Print one line for each checker, then the FAIL and WARN lines of each checker.
    scope = "full check" if full else f"{len(files)} changed files"
    print(f"DOCS CHECK ({scope})")
    for result in results:
        print(f"{result.status}: {result.name}" + (f". {result.detail}" if result.detail else ""))
        for line in result.lines:
            print(f"    {line}")
    failed = sum(result.status == "FAIL" for result in results)
    not_run = sum(result.status == "NOT RUN" for result in results)
    passed = len(results) - failed - not_run
    if not results:
        print("No document checker applies to these files.")
    print(f"DOCS CHECK: {len(results)} checks; {passed} passed; {failed} failed; {not_run} not run.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
