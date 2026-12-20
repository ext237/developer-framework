#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Find the mechanical problems in a change, so that the reviewer does not look for them by hand.

Usage: check_diff.py [--base main] [--worktree] [--diff FILE] [--root DIR]

The script reads the lines that the change adds, from "git diff <base>...HEAD".
With --worktree, it compares the base with the working folder, so it includes changes that are not committed.
With --diff, it reads a unified diff from a file, or from standard input when FILE is "-".

Each result has a check ID. references/diff-checks.md gives the rule for each ID.
    FAIL   The change breaks a rule. The reviewer reports it as a finding.
    CHECK  The change needs a decision that a script cannot make, such as an approval.
           The reviewer confirms it, and reports it only when the decision is missing.

CR14 and CR15 apply only in a project that setup installed: the root has .agents/setup.json.
A project can tell the script to ignore some paths, with the owner's approval.
Put the glob patterns in .agents/check-diff.json: {"ignore": ["tests/fixtures/**"]}.

Uses only the Python standard library. Run with Python 3.10 or later.
Exit codes: 0 = no FAIL results, 1 = one or more FAIL results, 2 = the diff cannot be read.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
import fnmatch
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

CONFIG = ".agents/check-diff.json"

# Files that hold text but no code. The code checks skip them. The path and conflict checks still apply.
NOT_CODE = {".md", ".markdown", ".txt", ".rst", ".json", ".lock", ".svg", ".csv", ".xml", ".yml", ".yaml", ".toml", ".ini"}

# Paths of test files, in the conventions of the languages that the framework supports.
TEST_PATH = re.compile(
    r"(^|/)(tests?|__tests__|specs?|e2e)/"
    r"|(^|/)test_[^/]+\.py$|_test\.(py|go)$"
    r"|\.(test|spec)\.[cm]?[jt]sx?$"
    r"|Tests?\.(php|swift|cs)$|\.Tests\.ps1$"
)

# Lines that start one test. The script counts them to find removed tests.
TEST_DEFINITION = re.compile(
    r"^\s*(async\s+)?def\s+test"
    r"|^\s*(it|test)\s*\("
    r"|^\s*(public\s+)?function\s+test\w*\s*\("
    r"|^\s*func\s+test\w*\s*\("
    r"|^\s*@Test\b|^\s*\[(Fact|Theory|Test|TestMethod)\]"
    r"|^\s*It\s+[\"']"
)

CONFLICT = re.compile(r"^(<{7}|>{7})( |$)")

LOCAL_PATH = re.compile(
    r"/Users/(?!(Shared|user|username|you|name|example|runner|me)/)[A-Za-z0-9._-]+/"
    r"|/home/(?!(user|username|you|name|example|runner|me)/)[A-Za-z0-9._-]+/"
    r"|\b[A-Za-z]:\\{1,2}Users\\{1,2}"
)

SUPPRESSION = re.compile(
    r"eslint-disable(-next-line|-line)?|biome-ignore|stylelint-disable(-next-line|-line)?"
    r"|@ts-ignore|@ts-expect-error"
    r"|#\s*noqa\b|#\s*type:\s*ignore|pylint:\s*disable|#\s*nosec\b"
    r"|phpcs:(ignore|disable)|@phpstan-ignore|@psalm-suppress"
    r"|swiftlint:disable|shellcheck\s+disable|rubocop:disable"
    r"|#pragma\s+warning\s+disable|SuppressMessage|NOSONAR"
)
REASON = re.compile(r"\s--\s+\w|\breason:\s*\w|Justification\s*=\s*[\"'][^\"']+[\"']", re.IGNORECASE)

TODO = re.compile(r"\b(TODO|FIXME|HACK)\b")
TODO_ID = re.compile(r"\b[A-Z][A-Z0-9]*-(DEF-)?\d+(-T\d+)?\b|#\d+\b|https?://")

DEBUG = re.compile(
    r"^\s*debugger\s*;?\s*$"
    r"|\bbreakpoint\s*\(\s*\)|\bpdb\.set_trace\s*\(|^\s*import\s+i?pdb\b"
    r"|\bvar_dump\s*\(|\bprint_r\s*\((?![^)]*,\s*true\s*\))"
    r"|(?<![\w>$:.])dd\s*\(|\bbinding\.pry\b|\bconsole\.debug\s*\("
)

EMPTY_CATCH_LINE = re.compile(r"\bcatch\b\s*(\([^)]*\))?\s*\{\s*\}|^\s*except\b[^:]*:\s*(pass|\.\.\.)\s*$")
CATCH_OPEN = re.compile(r"\bcatch\b\s*(\([^)]*\))?\s*\{\s*$|^\s*except\b[^:]*:\s*$")
CATCH_BODY_EMPTY = re.compile(r"^\s*(\}|pass|\.\.\.)\s*$")
COMMENT = re.compile(r"//|/\*|#")

FOCUSED_TEST = re.compile(r"\b(it|test|describe|context)\.only\s*\(|\b(fit|fdescribe)\s*\(")
SKIPPED_TEST = re.compile(
    r"\b(it|test|describe|context)\.(skip|todo|fixme)\s*\(|\b(xit|xdescribe|xtest)\s*\("
    r"|@pytest\.mark\.(skip|skipif|xfail)\b|\bpytest\.skip\s*\(|@unittest\.(skip|skipIf|skipUnless|expectedFailure)\b"
    r"|\bself\.skipTest\s*\(|markTestSkipped\s*\(|markTestIncomplete\s*\("
    r"|\bXCTSkip\b|@Disabled\b|\[Ignore\]|\bt\.Skip\s*\(|\s-Skip\b"
)
FIXED_WAIT = re.compile(
    r"\bwaitForTimeout\s*\(|\b(time|asyncio)\.sleep\s*\(|(?<![\w.])u?sleep\s*\(\s*\d"
    r"|Thread\.sleep\s*\(|Task\.Delay\s*\(|\bcy\.wait\s*\(\s*\d|\bStart-Sleep\b|^\s*sleep\s+\d"
)

# Folders and names of files that a build, a test run, or the system makes.
GENERATED_ANY_FOLDER = {"node_modules", "__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache"}
GENERATED_TOP_FOLDER = {"dist", "build", "coverage"}
GENERATED_NAMES = ("*.log", "*.pyc", ".DS_Store", "Thumbs.db", "*.min.js", "*.min.css", "*.map", "*.tmp", "*.swp", ".coverage")

CATCH_ALL_NAMES = {"utils", "util", "helpers", "helper", "common", "misc"}

# Secrets: API keys, tokens, and private keys. Gitleaks is the full scan. This is a first check only.
# A key with a fixed prefix is always a secret. A value after a name such as "api_key =" is a secret, unless the
# value itself is a placeholder. The rest of the line never turns off the check.
FIXED_SECRET = re.compile(
    r"\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{36,}|\bgithub_pat_[A-Za-z0-9_]{22,}"
    r"|\bxox[baprs]-[A-Za-z0-9-]{10,}|\b[sr]k_live_[A-Za-z0-9]{16,}|\bAIza[0-9A-Za-z_-]{35}"
    r"|\bsk-(proj-|ant-)?[A-Za-z0-9_-]{32,}|\bkey-[0-9a-f]{32}\b|-----BEGIN ([A-Z]+ )?PRIVATE KEY-----"
)
NAMED_SECRET = re.compile(
    r"(api[_-]?key|secret|token|passw(or)?d|auth_key|salt)[\"']?\]?\s*(=>|[:=,])\s*[\"']([^\"'\s]{16,})[\"']",
    re.IGNORECASE,
)
PLACEHOLDER = re.compile(r"^(.*example.*|.*placeholder.*|your[_-].*|.*x{6}.*|changeme.*|<[^>]*>|\$\{.*\}|\{\{.*\}\}|\*{4}.*)$",
                         re.IGNORECASE)
# A change must not add a Gitleaks allowlist or ignore file. It would turn off the scan for the change.
SECRET_SCAN_FILES = (".gitleaks.toml", ".gitleaksignore")


# Return True when the line has a secret: a key with a fixed prefix, or a named value that is not a placeholder.
def has_secret(text: str) -> bool:
    if FIXED_SECRET.search(text):
        return True
    return any(not PLACEHOLDER.match(match.group(4)) for match in NAMED_SECRET.finditer(text))


# The framework folders. A project that ships does not include them. Keep the same as check_framework_use.py.
FRAMEWORK_PATH = re.compile(r"(?<![\w.])\.(agents|claude|codex)/(skills|agents|hooks)\b")
FRAMEWORK_FOLDERS = (".agents/skills/**", ".agents/agents/**", ".claude/skills/**", ".claude/agents/**",
                     ".codex/agents/**", ".claude/hooks/**")
# Files that can name a framework path: the framework files, and the tool settings that do not ship.
FRAMEWORK_REFERENCE_ALLOWED = (
    ".agents/**", ".claude/**", ".codex/**", "AGENTS.md", "CLAUDE.md", "framework-docs/**",
    ".github/**", ".gitlab-ci.yml", ".circleci/**", ".pre-commit-config.yaml", ".gitignore", ".gitattributes", ".vscode/**",
)

DEPENDENCY_FILES = (
    "package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock", "bun.lockb",
    "composer.json", "composer.lock",
    "requirements*.txt", "pyproject.toml", "uv.lock", "poetry.lock", "Pipfile", "Pipfile.lock",
    "Gemfile", "Gemfile.lock", "go.mod", "Cargo.toml", "Package.swift", "Package.resolved",
    "*.csproj", "packages.config", "Directory.Packages.props",
)


@dataclass
class FileChange:
    """One file in the diff: its path, its status, and the lines that the change adds and removes."""

    path: str
    status: str = "modified"  # added, deleted, or modified
    added: list[tuple[int, str]] = field(default_factory=list)
    removed: list[str] = field(default_factory=list)


@dataclass
class Result:
    """One result line: FAIL or CHECK, the check ID, the place, and the message."""

    level: str
    check: str
    place: str
    message: str


# Read the path from a "diff --git a/<old> b/<new>" line. The new path is after the last " b/".
def path_from_header(line: str) -> str:
    rest = line[len("diff --git "):]
    index = rest.rfind(" b/")
    return rest[index + 3:] if index >= 0 else rest


# Split a unified diff into one FileChange for each file, with the line number of each added line.
def parse_diff(text: str) -> list[FileChange]:
    files: list[FileChange] = []
    current: FileChange | None = None
    new_line = 0
    for line in text.splitlines():

        # A new file section starts.
        if line.startswith("diff --git "):
            current = FileChange(path_from_header(line))
            files.append(current)
            continue
        if current is None:
            continue

        # File header lines: the status and the final path.
        if line.startswith("new file mode"):
            current.status = "added"
        elif line.startswith("deleted file mode"):
            current.status = "deleted"
        elif line.startswith("+++ "):
            target = line[4:].split("\t")[0]
            if target != "/dev/null":
                current.path = target[2:] if target.startswith("b/") else target
        elif line.startswith("--- "):
            continue

        # A hunk header gives the first line number in the new file.
        elif line.startswith("@@"):
            match = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)", line)
            new_line = int(match.group(1)) if match else 0

        # Added, removed, and context lines.
        elif line.startswith("+"):
            current.added.append((new_line, line[1:]))
            new_line += 1
        elif line.startswith("-"):
            current.removed.append(line[1:])
        elif line.startswith(" "):
            new_line += 1
    return files


# Return True when the path matches one of the glob patterns. A pattern with no "/" matches the file name.
def path_matches(path: str, patterns: list[str] | tuple[str, ...]) -> bool:
    name = PurePosixPath(path).name
    for pattern in patterns:
        target = path if "/" in pattern else name
        if fnmatch.fnmatchcase(target, pattern):
            return True
    return False


# Return True when the file is a test file.
def is_test_file(path: str) -> bool:
    return bool(TEST_PATH.search(path))


# Return True when the code checks apply to the file.
def is_code_file(path: str) -> bool:
    suffix = PurePosixPath(path).suffix.lower()
    return suffix not in NOT_CODE and not path_matches(path, DEPENDENCY_FILES)


# Check the path of a file that the change adds: generated files, catch-all names, and framework folders.
def check_new_path(change: FileChange, results: list[Result], installed: bool) -> None:
    """installed: the project has .agents/setup.json. The framework folder checks apply only then."""
    parts = PurePosixPath(change.path).parts
    generated = (
        GENERATED_ANY_FOLDER.intersection(parts)
        or (len(parts) > 1 and parts[0] in GENERATED_TOP_FOLDER)
        or path_matches(change.path, GENERATED_NAMES)
    )
    if generated:
        results.append(Result("FAIL", "CR11", change.path, "Generated, build, or log file added."))
    if PurePosixPath(change.path).stem.lower() in CATCH_ALL_NAMES and is_code_file(change.path):
        results.append(Result("FAIL", "CR12", change.path, "Catch-all file name. Name the file for its one topic."))
    if installed and path_matches(change.path, FRAMEWORK_FOLDERS) and not path_matches(change.path, (".claude/hooks/state/**",)):
        results.append(Result("CHECK", "CR15", change.path, "New file in a framework folder. Only setup adds files there."))


# Check the tests that the change removes: a deleted test file, or fewer test definitions.
def check_removed_tests(change: FileChange, results: list[Result]) -> None:
    if not is_test_file(change.path):
        return
    if change.status == "deleted":
        results.append(Result("CHECK", "CR10", change.path, "Test file deleted. Confirm the approval."))
        return
    removed = sum(1 for text in change.removed if TEST_DEFINITION.search(text))
    added = sum(1 for _, text in change.added if TEST_DEFINITION.search(text))
    if removed > added:
        results.append(Result("CHECK", "CR10", change.path, f"{removed - added} fewer tests. Confirm the approval."))


# Return True when the suppression on this line, or the comment on the line before, gives a reason.
def has_reason(text: str, match: re.Match, previous: str) -> bool:
    return bool(REASON.search(text[match.start():]) or re.search(r"\breason:\s*\w", previous, re.IGNORECASE))


# Check one added line of a code file. "previous" is the added line just before it, or "".
def check_code_line(path: str, number: int, text: str, previous: str, results: list[Result]) -> None:
    place = f"{path}:{number}"

    # Linter suppressions, notes without an ID, and debug statements.
    suppression = SUPPRESSION.search(text)
    if suppression and not has_reason(text, suppression, previous):
        results.append(Result("FAIL", "CR02", place, "Linter suppression without a reason."))
    if TODO.search(text) and not TODO_ID.search(text):
        results.append(Result("FAIL", "CR03", place, "TODO, FIXME, or HACK without a task, defect, or issue ID."))
    if DEBUG.search(text):
        results.append(Result("FAIL", "CR04", place, "Debug statement."))

    # An empty catch on one line, or a catch line followed by an empty body. A comment gives the reason.
    one_line = EMPTY_CATCH_LINE.search(text) and not COMMENT.search(text.split("{")[-1].split(":")[-1])
    two_lines = CATCH_OPEN.search(previous) and CATCH_BODY_EMPTY.match(text) and not COMMENT.search(previous + text)
    if one_line or two_lines:
        results.append(Result("FAIL", "CR05", place, "Error caught and ignored without a comment that says why."))

    # Test files only: focused tests, skipped tests, and fixed waits.
    if is_test_file(path):
        if FOCUSED_TEST.search(text):
            results.append(Result("FAIL", "CR07", place, "Focused test. The other tests do not run."))
        if SKIPPED_TEST.search(text):
            results.append(Result("CHECK", "CR08", place, "Skipped test. Confirm the approval."))
        if FIXED_WAIT.search(text):
            results.append(Result("FAIL", "CR09", place, "Fixed wait in a test. Wait for the result or the event."))


# Check the lines that one file adds.
def check_lines(change: FileChange, results: list[Result], installed: bool) -> None:
    code = is_code_file(change.path)
    previous_number, previous = -1, ""
    for number, text in change.added:
        before = previous if number == previous_number + 1 else ""
        place = f"{change.path}:{number}"
        if CONFLICT.match(text):
            results.append(Result("FAIL", "CR01", place, "Merge conflict marker."))
        if any(match.group() != "/Users/test/" or not is_test_file(change.path)
               for match in LOCAL_PATH.finditer(text)):
            results.append(Result("FAIL", "CR06", place, "Local path of one computer or one person."))
        if installed and FRAMEWORK_PATH.search(text) and not path_matches(change.path, FRAMEWORK_REFERENCE_ALLOWED):
            results.append(Result("FAIL", "CR14", place, "Path in a framework folder. The shipped project does not have it."))
        if code:
            check_code_line(change.path, number, text, before, results)
        previous_number, previous = number, text


# Check only for secrets. The ignore patterns of a project cannot turn off this check.
def check_secrets(change: FileChange, results: list[Result]) -> None:
    if PurePosixPath(change.path).name in SECRET_SCAN_FILES and change.status != "deleted":
        results.append(Result("FAIL", "CR16", change.path, "Gitleaks allowlist or ignore file. Nobody can turn off the secret scan."))
    for number, text in change.added:
        if has_secret(text):
            results.append(Result("FAIL", "CR16", f"{change.path}:{number}", "Secret, such as an API key. Remove it, and tell the owner to rotate it."))


# Run each check on each file. The ignore patterns exclude a file from each check except the secret check.
def check_changes(files: list[FileChange], ignore: list[str], installed: bool = True) -> list[Result]:
    results: list[Result] = []
    for change in files:
        check_secrets(change, results)
        if path_matches(change.path, ignore):
            continue
        if change.status == "added":
            check_new_path(change, results, installed)
        if path_matches(change.path, DEPENDENCY_FILES) and change.status != "deleted":
            results.append(Result("CHECK", "CR13", change.path, "Dependency file changed. Apply the dependencies review."))
        check_removed_tests(change, results)
        if change.status != "deleted":
            check_lines(change, results, installed)
    return results


# Read the project's ignore patterns. A file that is missing or not valid JSON gives no patterns.
def read_ignore(root: Path) -> list[str]:
    path = root / CONFIG
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print(f"DIFF: {CONFIG} is not valid JSON; no paths ignored", file=sys.stderr)
        return []
    patterns = data.get("ignore", []) if isinstance(data, dict) else []
    return [pattern for pattern in patterns if isinstance(pattern, str)]


# Get the diff text from git, from a file, or from standard input.
def read_diff(args: argparse.Namespace) -> str:
    if args.diff == "-":
        return sys.stdin.read()
    if args.diff:
        return Path(args.diff).read_text(encoding="utf-8")
    command = ["git", "-c", "core.quotePath=false", "diff", "--text", "--no-color", "--no-ext-diff", "--unified=0", "--find-renames"]
    if args.worktree:
        base = subprocess.run(["git", "merge-base", args.base, "HEAD"], cwd=args.root, capture_output=True, text=True, check=True)
        command.append(base.stdout.strip())
    else:
        command.append(f"{args.base}...HEAD")
    # "--text" shows a file that .gitattributes marks as binary, so that a secret cannot hide in it. A real binary
    # file, such as an image, then has bytes that are not UTF-8. Replace them, so the script does not stop.
    return subprocess.run(command, cwd=args.root, capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stdout


# Read the arguments, run the checks, and print the results.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base", default="main", help="the branch or commit that the change starts from")
    parser.add_argument("--worktree", action="store_true", help="include changes that are not committed")
    parser.add_argument("--diff", help="read a unified diff from this file, or from standard input with -")
    parser.add_argument("--root", default=".", help="the repository root")
    args = parser.parse_args()

    # Read the diff. A git error stops the script with exit code 2.
    try:
        text = read_diff(args)
    except (OSError, subprocess.CalledProcessError) as error:
        detail = getattr(error, "stderr", "") or str(error)
        print(f"DIFF: cannot read the diff: {detail.strip()}", file=sys.stderr)
        return 2

    # Run the checks and print one line for each result, then the summary.
    files = parse_diff(text)
    # The framework folder checks apply only in a project that setup installed, not in the framework source.
    results = check_changes(files, read_ignore(Path(args.root)), (Path(args.root) / ".agents" / "setup.json").is_file())
    for result in results:
        print(f"{result.level} {result.check} {result.place}: {result.message}")
    failures = sum(1 for result in results if result.level == "FAIL")
    checks = len(results) - failures
    print(f"DIFF: {len(files)} files; {failures} failures; {checks} checks for the reviewer.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
