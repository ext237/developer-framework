#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Run the checks that a change must pass before it merges. End with one summary line.

Usage: merge_checks.py [--base REF] [--pre-push] [--root DIR] [--python-test-timeout SECONDS]

--base REF   Check the commits after REF. Default: the merge base with origin/HEAD, else main.
--pre-push   Git runs the script from the pre-push hook. The script reads the pushed refs on
             standard input, and checks the commits that the push sends.
--fix        Before the checks, apply the safe lint fixes ("fix" in .claude/hooks/checks.json) to the
             changed files. The coordinator uses it before a merge, so that no agent fixes what a
             script can fix. Then commit the fixed files. A push never uses it.
--python-test-timeout  Set a shorter Python test file limit. The default and maximum are 900 seconds.

The script runs each check that applies to the project and to the changed files:
- the secret scan with Gitleaks, on each change;
- the checker scripts of the installed skills, such as check_diff.py and check_writing.py;
- the lint checks in .claude/hooks/checks.json, when the project has the Claude Code hooks;
- each project test that has a header. In its first 10 lines, a test file names its tools and its command:
      // needs: node, @axe-core/playwright
      // run: npx playwright test tests/wcag/contrast.spec.js
  Any comment marker works: #, //, --, ;, /* */, or <!-- -->. A tool is a program on the PATH, or a
  package in node_modules/, .venv/, or vendor/. A file with "needs:" and no "run:" has its tools checked only.

Before any check runs, the script finds each tool. When a tool is missing, no check runs: a check that
cannot run is not a pass. The script stops, and names each missing tool and its install command.
When a check fails with "command not found", "No module named", or "Cannot find module", the script reports
a missing tool, not a failed check: the test header does not name that tool.
To push without the checks, use "git push --no-verify", and say why in the pull request.

A check can pass and still give lines that need the owner's review: a WARN line, a CHECK result for the reviewer,
or a checker that did NOT RUN. The script adds each new line to .agents/warnings.md, with the date. Git does not
track the file. The summary gives the number of lines in the file. The owner reviews them, and deletes each
reviewed line.

Uses only the Python standard library. Run with Python 3.10 or later.
Exit codes: 0 = each check passed, 1 = a check failed, 2 = the script cannot run, 3 = a tool is missing,
so no check ran.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import os
from pathlib import Path
import re
import runpy
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import date

SKILLS = Path(__file__).resolve().parents[2]
ZERO = "0" * 40
BOUNDED = runpy.run_path(str(Path(__file__).with_name("bounded_run.py")))
TIME_LIMIT = 600
PYTHON_TEST_LIMIT = BOUNDED["MAX_SECONDS"]
TARGET_SECONDS = BOUNDED["TARGET_SECONDS"]
TAIL_LINES = 15
HOOK_RULES = ".claude/hooks/checks.json"
HEADER_LINES = 10
# A header line starts with a comment marker. A YAML line such as "run: make" is not a header.
HEADER = re.compile(r"^\s*(?:#|//|--|;|/?\*+|<!--)\s*(needs|run):\s*(.*?)\s*(?:\*/|-->)?\s*$")
SKIP_FOLDERS = (".agents/", ".claude/", ".codex/", "node_modules/", "vendor/", ".venv/")
# The errors that mean a tool is missing, not that a test failed.
NOT_FOUND = [re.compile(pattern) for pattern in (r"([\w.@/+-]+): command not found", r"command not found: ([\w.@/+-]+)",
             r"No module named '([^']+)'", r"Cannot find module '([^']+)'",
             r"'([^']+)' is not recognized as an internal or external command")]
WARNINGS_FILE = ".agents/warnings.md"
WARNINGS_HEADER = """# Warnings for review

The pre-push checks passed with these warnings. Review each line. Fix the cause, or accept it.
Then delete the line. The checks add each new warning, with the date that they found it.
Git does not track this file.

"""
# The lines that need the owner's review: a warning, a CHECK result for the reviewer, or a checker that did not run.
WARNING_LINE = re.compile(r"^\s*(?:WARN |CHECK [A-Z]{2}\d+ |NOT RUN: )")
LINE_NUMBER = re.compile(r":\d+(?=[:\s])")
TERMINAL_CODE = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07]*\x07")


# Run a command in the project. Return the exit code, or None when the program is missing, and the output.
# The tools get no color, and the output loses each color code, so that a model can read the error lines.
def run(cmd: list[str], root: Path, timeout: int | None = TIME_LIMIT, python_test: bool = False) -> tuple[int | None, str]:
    env = {**os.environ, "NO_COLOR": "1", "FORCE_COLOR": "0"}
    try:
        if python_test:
            result = BOUNDED["run_bounded"](cmd, root, timeout=timeout, env=env)
        else:
            result = subprocess.run(cmd, cwd=root, capture_output=True, text=True, timeout=timeout, check=False, env=env)
    except FileNotFoundError:
        return None, ""
    except subprocess.TimeoutExpired:
        return 1, f"stopped at the {timeout}-second limit"
    return result.returncode, TERMINAL_CODE.sub("", result.stdout + result.stderr)


def is_python_test(name: str) -> bool:
    """The five- and fifteen-minute rules apply only to Python test files."""
    return name.startswith("Test ") and name.lower().endswith(".py")


def git(args: list[str], root: Path) -> str:
    code, output = run(["git", *args], root)
    return output.strip() if code == 0 else ""


# Find the base commit. For a push, use the remote commit of each pushed ref.
def find_base(root: Path, pushed: list[str]) -> str | None:
    """Returns None when the push only deletes refs, so there is nothing to check."""
    if pushed:
        lines = [line.split() for line in pushed if len(line.split()) == 4]
        sending = [parts for parts in lines if parts[1] != ZERO]
        if not sending:
            return None
        # A new branch on the remote has no remote commit. Then use the merge base below.
        for _, _, _, remote_sha in sending:
            if remote_sha != ZERO and run(["git", "cat-file", "-e", remote_sha], root)[0] == 0:
                return remote_sha
    for ref in ("origin/HEAD", "origin/main", "main"):
        base = git(["merge-base", "HEAD", ref], root)
        if base:
            return base
    return "HEAD~1"


# Find each pushed branch that is not the checked-out commit. The checks read the files on disk,
# so they cannot check a different branch. A tag is not a branch: a push of a tag is not checked here.
def other_branches(root: Path, pushed: list[str]) -> list[str]:
    head = git(["rev-parse", "HEAD"], root)
    others = []
    for parts in (line.split() for line in pushed):
        if len(parts) != 4 or parts[1] == ZERO or not parts[2].startswith("refs/heads/"):
            continue
        if git(["rev-parse", f"{parts[1]}^{{commit}}"], root) != head:
            others.append(parts[2].removeprefix("refs/heads/"))
    return others


# The warnings file is never checked, also when Git tracks it by mistake: it quotes the text of each warning.
def changed_files(root: Path, base: str) -> list[str]:
    output = git(["diff", "--name-only", "--diff-filter=ACMR", f"{base}...HEAD"], root)
    return [line for line in output.splitlines() if line and line != WARNINGS_FILE]


def has_skill(name: str) -> bool:
    return (SKILLS / name / "SKILL.md").is_file()


def script(skill: str, name: str) -> str:
    return str(SKILLS / skill / "scripts" / name)


# Return the install command of a program from the tools.json files of the installed skills.
def install_hint(program: str) -> str:
    """A tool with the same name wins. Else a tool whose check command starts with the program."""
    tools = []
    for path in sorted(SKILLS.glob("*/tools.json")):
        try:
            tools += json.loads(path.read_text(encoding="utf-8")).get("tools", [])
        except (OSError, json.JSONDecodeError):
            continue
    by_name = [tool for tool in tools if tool.get("name", "").lower() == program.lower()]
    by_check = [tool for tool in tools if isinstance(tool.get("check"), str) and tool["check"].split()[:1] == [program]]
    for tool in by_name + by_check:
        install = tool.get("install")
        if isinstance(install, dict):
            install = install.get({"darwin": "macos", "win32": "windows"}.get(sys.platform, "linux"))
        if install:
            return str(install)
    return "see the tool's documentation"


# The secret scan. The scanned code cannot turn it off: the team-workflow skill's references/ci.md gives the rule.
def gitleaks_command(root: Path, base: str, scan: Path) -> list[str]:
    (scan / "ignore").mkdir(exist_ok=True)
    (scan / "gitleaks.toml").write_text("[extend]\nuseDefault = true\n", encoding="utf-8")
    return ["gitleaks", "git", "--redact", "--no-banner", "--ignore-gitleaks-allow", "--config", str(scan / "gitleaks.toml"),
            "--gitleaks-ignore-path", str(scan / "ignore"), f"--log-opts=--text {base}..HEAD", "."]


def matches(path: str, patterns: list[str]) -> bool:
    return any(fnmatch.fnmatch(path, pattern) or fnmatch.fnmatch(Path(path).name, pattern) for pattern in patterns)


# The lint checks of the Claude Code hooks, on the changed files. A missing config file means the check does not apply.
# The key "fix" returns the safe fix commands of the checks that have one, in place of the check commands.
def hook_checks(root: Path, files: list[str], key: str = "command") -> list[tuple[str, list[str] | str]]:
    path = root / HOOK_RULES
    if not path.is_file():
        return []
    items: list[tuple[str, list[str] | str]] = []
    for check in json.loads(path.read_text(encoding="utf-8")).get("checks", []):
        if key not in check:
            continue
        skills = check["skill"] if isinstance(check["skill"], list) else [check["skill"]]
        selected = [file for file in files if matches(file, check["files"])]
        if not selected or not any(has_skill(name) for name in skills):
            continue
        # A need is a program or a project file. "a|b" means that one of the two is sufficient. A missing project
        # file, such as a config file, means that the check does not apply. A missing program is MISSING.
        is_program = lambda choice: "/" not in choice and "." not in choice
        unmet = [need.split("|") for need in check.get("needs", [])
                 if not any(shutil.which(c) if is_program(c) else (root / c).exists() for c in need.split("|"))]
        if any(not any(is_program(c) for c in choices) for choices in unmet):
            continue
        if unmet:
            items.append((check["name"], next(c for c in unmet[0] if is_program(c))))
            continue
        command: list[str] = []
        for part in check[key]:
            command += selected if part == "{files}" else [sys.executable if part == "{python}" else part]
        items.append((check["name"], command))
    return items


# Return True when a tool is a program on the PATH, or a package that the project installed.
def tool_ready(root: Path, name: str) -> bool:
    if shutil.which(name) or (root / "node_modules" / name).is_dir() or (root / "vendor" / name).is_dir():
        return True
    package = name.replace("-", "_").lower()
    return any(path.name.lower() == package for path in [*root.glob(".venv/lib/*/site-packages/*"),
                                                         *root.glob(".venv/Lib/site-packages/*")])


# Return each project test that has a header: (path, tools, command or None).
def test_headers(root: Path) -> list[tuple[str, list[str], list[str] | None]]:
    listed = git(["ls-files", "--cached", "--others", "--exclude-standard"], root).splitlines()
    tests = []
    for name in listed:
        if name.startswith(SKIP_FOLDERS) or not (root / name).is_file():
            continue
        try:
            with (root / name).open(encoding="utf-8", errors="ignore") as handle:
                head = [handle.readline() for _ in range(HEADER_LINES)]
        except OSError:
            continue
        fields = {}
        for line in head:
            match = HEADER.match(line)
            if match and match.group(1) not in fields:
                fields[match.group(1)] = match.group(2)
        if fields:
            needs = [tool for tool in re.split(r"[,\s]+", fields.get("needs", "")) if tool]
            tests.append((name, needs, shlex.split(fields["run"]) if fields.get("run") else None))
    return tests


# Return the document checks of the installed skills, for a project without the docs-repository skill.
def document_checks(py: str, root: Path, md: list[str]) -> list[tuple[str, list[str] | str]]:
    items: list[tuple[str, list[str] | str]] = []
    if has_skill("asd-ste100") and md:
        items.append(("Writing", [py, "-I", script("asd-ste100", "check_writing.py"), *md]))
    if has_skill("docs-features") and (root / "docs" / "milestones").is_dir():
        items.append(("Feature documents", [py, "-I", script("docs-features", "check_feature_docs.py"), "docs"]))
    if has_skill("docs-features") and (root / "docs" / "project" / "PROJECT.md").is_file():
        items.append(("Project spec", [py, "-I", script("docs-features", "check_project_spec.py"), "docs"]))
    if has_skill("docs-tasks") and (root / "docs" / "milestones").is_dir():
        items.append(("Task documents", [py, "-I", script("docs-tasks", "check_tasks.py"), "docs", "--root", "."]))
    return items


# Return the checks that apply: (name, command), or (name, missing program).
def plan(root: Path, base: str, files: list[str], scan: Path) -> list[tuple[str, list[str] | str]]:
    py = sys.executable
    md = [file for file in files if file.endswith(".md")]
    pyfiles = [file for file in files if file.endswith(".py") and not file.startswith(".agents/")]
    php = [file for file in files if file.endswith(".php")]
    items: list[tuple[str, list[str] | str]] = []
    items.append(("Secret scan (Gitleaks)", gitleaks_command(root, base, scan) if shutil.which("gitleaks") else "gitleaks"))
    if has_skill("code-review"):
        items.append(("Diff checks", [py, "-I", script("code-review", "check_diff.py"), "--base", base]))
        if (root / ".agents" / "setup.json").is_file():
            items.append(("Framework folder use", [py, "-I", script("code-review", "check_framework_use.py")]))
    # The document check runs the repository, feature, project, task, and writing checkers, with a profile for each file.
    # Without the docs-repository skill, run the checkers of the other installed skills one at a time.
    if has_skill("docs-repository"):
        items.append(("Documents", [py, "-I", script("docs-repository", "check_docs.py"), "--root", ".", "--since", base]))
    else:
        items += document_checks(py, root, md)
    if has_skill("python") and pyfiles:
        items.append(("Python structure", [py, "-I", script("python", "check_py_structure.py"), *pyfiles]))
    if has_skill("php") and php:
        items.append(("PHP structure", ["php", script("php", "check_php_structure.php"), *php] if shutil.which("php") else "php"))
    # A hook check with the same name as a skill check runs one time only.
    names = {name for name, _ in items}
    items += [item for item in hook_checks(root, files) if item[0] not in names]
    # Each project test with a header. A test with a missing tool adds one item for each missing tool.
    for path, needs, command in test_headers(root):
        absent = [tool for tool in needs if not tool_ready(root, tool)]
        if command and not absent and not tool_ready(root, command[0]):
            absent.append(command[0])
        items += [(f"Test {path}", tool) for tool in absent]
        if command and not absent:
            items.append((f"Test {path}", command))
    return items


# Add each new warning to the warnings file. Return the number of warnings in the file.
def record_warnings(root: Path, found: list[str]) -> int:
    """A warning is new when the file has no line with the same text. Line numbers are not compared,
    because they change when a file above the warning changes."""
    path = root / WARNINGS_FILE
    text = path.read_text(encoding="utf-8") if path.is_file() else WARNINGS_HEADER
    entries = [line for line in text.splitlines() if line.startswith("- ")]
    known = {LINE_NUMBER.sub("", line.split(" ", 2)[-1]) for line in entries}
    added = []
    for warning in found:
        if LINE_NUMBER.sub("", warning) not in known:
            known.add(LINE_NUMBER.sub("", warning))
            added.append(f"- {date.today().isoformat()} {warning}")
    if added:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text.rstrip("\n") + "\n" + ("\n" if not entries else "") + "\n".join(added) + "\n", encoding="utf-8")
    return len(entries) + len(added)


# Apply the safe lint fixes of the hook checks to the changed files. Print each fixed file. Return the fixed files.
def apply_fixes(root: Path, files: list[str]) -> list[str]:
    """A fix with a missing tool does not run. The check after it reports the missing tool."""
    before = {file: (root / file).read_bytes() for file in files if (root / file).is_file()}
    for name, action in hook_checks(root, files, "fix"):
        if isinstance(action, list):
            run(action, root)  # The exit code does not matter. The check reports each problem that is left.
    fixed = [file for file, content in before.items() if (root / file).is_file() and (root / file).read_bytes() != content]
    for file in fixed:
        print(f"FIXED  {file}")
    return fixed


# Return the warning lines of one check, with the check name in front of each line.
def warnings_in(name: str, output: str) -> list[str]:
    return [f"{name}: {line.strip()}" for line in output.splitlines() if WARNING_LINE.match(line)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base")
    parser.add_argument("--pre-push", action="store_true")
    parser.add_argument("--fix", action="store_true")
    parser.add_argument("--python-test-timeout", type=int, default=PYTHON_TEST_LIMIT, help="seconds per Python test file, 1 to 900")
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    if not 1 <= args.python_test_timeout <= PYTHON_TEST_LIMIT:
        parser.error("--python-test-timeout must be 1 to 900 seconds")
    root = args.root.resolve()
    label = "PRE-PUSH" if args.pre_push else "MERGE CHECKS"
    if args.fix and args.pre_push:
        print(f"{label} BLOCKED: --fix does not run in a push. A push never changes the code that it sends.", file=sys.stderr)
        return 2
    if not shutil.which("git") or not git(["rev-parse", "--git-dir"], root):
        print(f"{label} BLOCKED: git is missing, or {root} is not a Git repository.", file=sys.stderr)
        return 2

    # Find what the push or the merge sends.
    pushed = sys.stdin.read().splitlines() if args.pre_push else []
    others = other_branches(root, pushed)
    if others:
        print(f"{label} BLOCKED: the push sends {', '.join(others)}, but that branch is not checked out.")
        print("The checks read the files on disk, so they cannot check that branch.")
        print("Check out the branch, and push again. To push without the checks: git push --no-verify.")
        return 1
    base = args.base or find_base(root, pushed)
    if base is None:
        print(f"{label}: the push only deletes branches. Nothing to check.")
        return 0
    files = changed_files(root, base)
    fixed = apply_fixes(root, files) if args.fix else []

    # Find each tool first. When one is missing, run no check: the run would only fail.
    line = "=" * 72
    with tempfile.TemporaryDirectory() as scan:
        checks = plan(root, base, files, Path(scan))
        missing: dict[str, list[str]] = {}
        for name, action in checks:
            if isinstance(action, str):
                missing.setdefault(action, []).append(name)
        if missing:
            print(f"{line}\n{label} STOPPED: no check ran. {len(missing)} tool(s) are missing:")
            for tool, names in sorted(missing.items()):
                print(f"  MISSING DEPENDENCY {tool} (needed by: {', '.join(names)}): {install_hint(tool)}")
            print("Agent: stop all work now. Do not look up versions, and do not try another way to run the checks.")
            print("In your next message, tell the owner each missing tool and its install command, and ask:")
            print('"Do you want to install it, or should I?" Then push again.')
            print(f"To push without the checks: git push --no-verify. Say why in the pull request.\n{line}")
            return 3

        # Run each check. Show one line for each check.
        failed, warnings, start = [], [], time.monotonic()
        for name, action in checks:
            began = time.monotonic()
            python_test = is_python_test(name)
            timeout = args.python_test_timeout if python_test else None if name.startswith("Test ") else TIME_LIMIT
            code, output = run(action, root, timeout=timeout, python_test=python_test)
            seconds = time.monotonic() - began
            if python_test and seconds > TARGET_SECONDS:
                print(f"NOTE   {seconds:6.1f}s  {name}: exceeded the 300-second target")
            warnings += warnings_in(name, output)
            # A tool that no header names: the check could not run. Stop, and run no more checks.
            found = [match.group(1) for pattern in NOT_FOUND for match in pattern.finditer(output)]
            if code is None or (code != 0 and found and "TIMEOUT:" not in output):
                tool = action[0] if code is None else found[0]
                print(f"STOP   {seconds:6.1f}s  {name}")
                print(f"{line}\n{label} STOPPED: {name} needs {tool}, and {tool} is missing.")
                print(f"  MISSING DEPENDENCY {tool} (needed by: {name}): {install_hint(tool)}")
                print(f"Add {tool} to the needs: line of the test. Agent: stop all work now. In your next message,")
                print('tell the owner the tool and its install command, and ask: "Do you want to install it, or should I?"')
                print("Then push again.")
                print(f"To push without the checks: git push --no-verify. Say why in the pull request.\n{line}")
                return 3
            if code == 0:
                print(f"PASS   {seconds:6.1f}s  {name}")
            else:
                failed.append(name)
                print(f"FAIL   {seconds:6.1f}s  {name}")
                print("\n".join(output.rstrip().splitlines()[-TAIL_LINES:]))

    # End with one summary that a person sees without reading the lines above.
    seconds = time.monotonic() - start
    # A warnings file that cannot be written does not change the result of the checks.
    try:
        count = record_warnings(root, warnings)
        review = f"{count} warning(s) wait for the owner's review in {WARNINGS_FILE}." if count else ""
    except OSError as error:
        review = f"The checks cannot write {WARNINGS_FILE}: {error}. {len(warnings)} warning(s) are not recorded."
    if fixed:
        review = f"{len(fixed)} file(s) have lint fixes that are not committed. Commit them. {review}".strip()
    if not failed:
        print(f"{line}\n{label} PASS: each check passed, in {seconds:.1f} seconds.")
        print(f"{review}\n{line}" if review else line)
        return 0
    print(line)
    print(f"{label} BLOCKED: {len(failed)} check(s) failed: {', '.join(failed)}.")
    print("Fix each failure. Then push again.")
    print("To push without the checks: git push --no-verify. Say why in the pull request.")
    if review:
        print(review)
    print(line)
    return 1

if __name__ == "__main__":
    sys.exit(main())
