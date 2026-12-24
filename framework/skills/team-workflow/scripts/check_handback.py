#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Check a developer hand-back before the coordinator accepts a question, an escalation, or a Done result.

Usage: check_handback.py HAND_BACK_FILE --task TASK_FILE [--session SESSION_FILE] [--base COMMIT] [--root DIR]

The hand-back uses the format in assets/handoff-template.md. The docs-tasks skill's
references/tiers.md gives the rules, in "Questions and escalation claims".

The script fails these hand-backs:
1. A result that is not in the template.
2. A Question or an Escalated result without a quote of 3 or more words from the task.
3. A question after the task has 2 questions. Then raise the tier.
4. A claim that is not "Tier rule, row <1 to 6>" or "Test fails". A "Test fails" claim needs evidence.
5. An escalation with fewer than 5 tool calls in the session file.
6. A "Test fails" claim with no test command in the session file.
7. A Done result of a t0 or t1 task with a stub or a TODO marker in a line that the change added.
8. A Done result that changed a protected test file: a file on the task's **Test file:** line.
   The task author wrote these tests with the task file. The developer does not change them.
9. A Done result that added a skip marker, such as skip, xfail, or "expected failure", to a test file.
10. A Done result whose **Acceptance:** table does not give PASS or NOT RUN for each acceptance test of the task,
    and a line for each ID in **Covers** and each filled **Controls** line.
11. A Done result that changed, added, or deleted a file that the task's **Changes** section does not name.
    A document (.md, .txt, or .rst) is allowed. The developer agent stops and reports when the task needs more files.

It also warns, and does not fail, for these:
- An acceptance test with no assertion that compares a result with a value.
- A change of more than 400 lines of code, tests not counted. Two flags on one feature start a Specification lesson.
It prints the changed lines of code and of tests. The coordinator copies them into the task's **Done record:** line.

The session file is the Claude Code or the Codex session file of the run. The usage report finds it.
Uses only the Python standard library. Run with Python 3.10 or later.
A Done result needs --base, the base commit of the handoff.
Exit codes: 0 = PASS, 1 = one or more FAIL results, 2 = a file cannot be read.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

RESULTS = ("Done", "Changes needed", "Blocked", "Stopped", "Question", "Escalated")
MAX_QUESTIONS = 2
MIN_TOOL_CALLS = 5
TIER_ROWS = range(1, 7)
WEAK_TIERS = ("t0", "t1")
FIELD = re.compile(r"^\*\*([A-Za-z ]+):\*\*[ \t]*(.*)$")
QUOTE = re.compile(r"\"([^\"]+)\"|“([^”]+)”")
QUESTION_ENTRY = re.compile(r"^\*\*Q\d+\*\*", re.M)
TIER_LINE = re.compile(r"^\*\*Tier:\*\*\s*(t\d)\b", re.M)
TEST_FILE = re.compile(r"\*\*Test file:\*\*\s*`([^`]+)`")
TEST_COMMAND = re.compile(
    r"\b(pytest|unittest|phpunit|pest|jest|vitest|mocha|rspec|go test|cargo test|swift test|xcodebuild test|"
    r"dotnet test|npm (?:run )?test|pnpm (?:run )?test|yarn test|composer test|artisan test|make test|ctest|"
    r"busted|Invoke-Pester)\b"
)
# Case matters: a "todo" app has the word "todo" in its code.
STUB = re.compile(r"\b(TODO|FIXME|XXX)\b|NotImplementedError|[Nn]ot implemented|unimplemented!|todo!\(")
TEXT_FILES = (".md", ".txt", ".rst")  # Documents can name a TODO marker. The stub check reads only code.
SKIP = re.compile(r"@pytest\.mark\.(skip|xfail)|\bunittest\.skip|\bmarkTestSkipped\b|\bmarkTestIncomplete\b|"
                  r"@[Ss]kip\b|@Disabled\b|\b(it|test|describe)\.(skip|todo)\(|\bxit\(|\bxdescribe\(|\bt\.Skip\(|"
                  r"expectedFailure|\bXCTSkip|\$this->skip\(")
ASSERTION = re.compile(r"\bassert|\bexpect\(|\bshould\b|XCTAssert|\$this->assert|->assert|\bt\.(Error|Fatal)|"
                       r"\bShould\b|\bverify\(", re.IGNORECASE)
MAX_CODE_LINES = 400  # A change above this size gets a review flag. See the docs-tasks skill's references/plan.md.
TEST_PATH = re.compile(r"(^|/)(tests?|spec|__tests__)/|(_test|\.test|\.spec|Test|Tests)\.\w+$")
CONTROL_FIELD = re.compile(r"^\*\*(Access|Input|Output|Data|Limits|Accessibility):\*\*\s*(.*)$", re.M)
COVERS = re.compile(r"^\*\*Covers:\*\*\s*(.*)$", re.M)
ITEM_ID = re.compile(r"[A-Z][A-Z0-9]*-\d{3}-[RQSN]\d{2,}")
CODE_SPAN = re.compile(r"`([^`\s]+)`")


# Split the hand-back into its fields. A value continues until the next field line.
def read_fields(text: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    name = ""
    for line in text.splitlines():
        match = FIELD.match(line)
        if match:
            name = match.group(1).strip()
            fields[name] = match.group(2)
        elif name:
            fields[name] += "\n" + line
    return {key: value.strip() for key, value in fields.items()}


# Return True when the field has no value.
def empty(value: str) -> bool:
    return value in ("", "None", "None.") or bool(re.fullmatch(r"\[.*\]", value, re.S))


# Make text comparable: one space between words, and no case.
def normal(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().lower()


# Return each quote of 3 or more words in the gap that the task contains.
def task_quotes(gap: str, task_text: str) -> list[str]:
    task = normal(task_text)
    quotes = [first or second for first, second in QUOTE.findall(gap)]
    return [quote for quote in quotes if len(quote.split()) >= 3 and normal(quote) in task]


# Return the tool calls of a Claude Code or a Codex session file, as one text each.
def tool_calls(path: Path) -> list[str]:
    """Claude Code: assistant messages with tool_use items. Codex: response items of a call type."""
    calls = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(entry, dict):
            continue

        # Claude Code session file.
        message = entry.get("message") or {}
        if entry.get("type") == "assistant" and isinstance(message.get("content"), list):
            for item in message["content"]:
                if isinstance(item, dict) and item.get("type") == "tool_use":
                    calls.append(f"{item.get('name', '')} {json.dumps(item.get('input'))}")

        # Codex session file.
        payload = entry.get("payload") or {}
        if entry.get("type") == "response_item" and payload.get("type") in ("function_call", "custom_tool_call", "local_shell_call"):
            body = payload.get("arguments") or payload.get("input") or payload.get("action")
            calls.append(f"{payload.get('name', '')} {body if isinstance(body, str) else json.dumps(body)}")
    return calls


# Return the lines that the change added since the base commit, with their files.
def added_lines(root: Path, base: str) -> list[tuple[str, str]]:
    result = subprocess.run(["git", "diff", "--unified=0", f"{base}..HEAD"], cwd=root, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise OSError(result.stderr.strip() or f"git diff {base}..HEAD failed")
    lines, name = [], ""
    for line in result.stdout.splitlines():
        if line.startswith("+++ "):
            name = line[6:] if line.startswith("+++ b/") else ""
        elif line.startswith("+") and name and not name.endswith(TEXT_FILES):
            lines.append((name, line[1:]))
    return lines


# Check a question: the quote, and the cap.
def check_question(fields: dict[str, str], task_text: str) -> list[str]:
    problems = []
    if empty(fields.get("Question", "")):
        problems.append("Question: give one question")
    section = task_text.split("## Questions", 1)
    count = len(QUESTION_ENTRY.findall(section[1].split("\n## ", 1)[0])) if len(section) == 2 else 0
    if count >= MAX_QUESTIONS:
        problems.append(f"the task has {count} questions, the maximum. Raise the tier")
    return problems


# Check an escalation: the claim, its evidence, and the work in the session file.
def check_claim(fields: dict[str, str], session: Path | None) -> list[str]:
    problems = []
    claim = fields.get("Claim", "")
    row = re.fullmatch(r"`?Tier rule, row (\d+)`?\.?", claim)
    test = re.fullmatch(r"`?Test fails`?\.?", claim)
    if row and int(row.group(1)) not in TIER_ROWS:
        problems.append(f"Claim: row {row.group(1)} is not a tier rule row (1 to 6)")
    elif not row and not test:
        problems.append("Claim: give `Tier rule, row <number>` or `Test fails`. A free-text reason is not a claim")
    if test and empty(fields.get("Evidence", "")):
        problems.append("Evidence: give the test command and its output")
    if session is None:
        problems.append("give --session: an escalation needs the session file of the run")
        return problems
    calls = tool_calls(session)
    if len(calls) < MIN_TOOL_CALLS:
        problems.append(f"the session has {len(calls)} tool calls. An escalation needs {MIN_TOOL_CALLS} or more")
    if test and not any(TEST_COMMAND.search(call) for call in calls):
        problems.append("the session ran no test command, but the claim is `Test fails`")
    return problems


# Check a Done result of a weak tier: no stub and no TODO marker in an added line.
def check_done(tier: str, root: Path, base: str | None) -> list[str]:
    if tier not in WEAK_TIERS:
        return []
    if not base:
        return [f"give --base: a Done result of a {tier} task needs the stub check"]
    status = subprocess.run(["git", "status", "--porcelain"], cwd=root, capture_output=True, text=True, check=False)
    if status.stdout.strip():
        return ["the worktree has changes that are not committed. Commit the work, then hand back Done"]
    problems = []
    for name, line in added_lines(root, base):
        if STUB.search(line):
            problems.append(f"{name}: stub or TODO marker in an added line: {line.strip()[:80]}")
    return problems


# Return the changed files since the base commit, with added and removed line counts.
def changed_files(root: Path, base: str) -> list[tuple[str, int]]:
    result = subprocess.run(["git", "diff", "--numstat", f"{base}..HEAD"], cwd=root, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise OSError(result.stderr.strip() or f"git diff {base}..HEAD failed")
    files = []
    for line in result.stdout.splitlines():
        added, removed, name = line.split("\t", 2)
        files.append((name, int(added) + int(removed) if added.isdigit() and removed.isdigit() else 0))
    return files


# Return the names of the files that the change added, changed, or deleted since the base commit.
def changed_names(root: Path, base: str) -> list[str]:
    result = subprocess.run(["git", "diff", "--name-only", "--no-renames", f"{base}..HEAD"], cwd=root,
                            capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise OSError(result.stderr.strip() or f"git diff {base}..HEAD failed")
    return [name for name in result.stdout.splitlines() if name]


# Return each code span in the task's Changes section. The file paths are among them.
def task_paths(task_text: str) -> set[str]:
    section = task_text.split("## Changes", 1)
    return set(CODE_SPAN.findall(section[1].split("\n## ", 1)[0] if len(section) == 2 else ""))


# Return True when Changes names the file, or a folder that contains it.
def named(name: str, paths: set[str]) -> bool:
    return name in paths or any(path.endswith("/") and name.startswith(path) for path in paths)


# Return the acceptance test names and the test files of the task.
def task_tests(task_text: str) -> tuple[list[str], list[str]]:
    section = task_text.split("## Acceptance tests", 1)
    body = section[1].split("\n## ", 1)[0] if len(section) == 2 else ""
    names = [match.group(1) for match in re.finditer(r"^\d+\.\s+`([^`]+)`", body, re.M)]
    return names, TEST_FILE.findall(body)


# Check a Done result of each tier: protected tests, the scope, skip markers, and the Acceptance table. Warn for weak tests and size.
def check_tests(fields: dict[str, str], task_text: str, root: Path, base: str) -> tuple[list[str], list[str]]:
    problems, warnings = [], []
    names, test_files = task_tests(task_text)
    files = changed_files(root, base)
    for name, _ in files:
        if name in test_files:
            problems.append(f"{name}: the change edits a protected test file. Ask the coordinator with a Question")

    # The scope: each changed file is in Changes, or is a document.
    paths = task_paths(task_text)
    for name in changed_names(root, base):
        if name not in test_files and not name.endswith(TEXT_FILES) and not named(name, paths):
            problems.append(f"{name}: the task's Changes section does not name this file. Report the need to the coordinator")
    for name, line in added_lines(root, base):
        if TEST_PATH.search(name) and SKIP.search(line):
            problems.append(f"{name}: skip marker in an added line: {line.strip()[:80]}")

    # The Acceptance table: each test with an honest result, each covered ID, and each filled Controls line.
    table = fields.get("Acceptance", "")
    for name in names:
        row = next((line for line in table.splitlines() if name in line), "")
        cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
        if not cells or cells[-1] not in ("PASS", "NOT RUN"):
            problems.append(f"Acceptance: give {name} with PASS or NOT RUN")
    covers = COVERS.search(task_text)
    for item in ITEM_ID.findall(covers.group(1) if covers else ""):
        if item not in table:
            problems.append(f"Acceptance: give a line for {item}, with the test that shows it")
    controls = task_text.split("## Controls", 1)
    for name, value in CONTROL_FIELD.findall(controls[1].split("\n## ", 1)[0] if len(controls) == 2 else ""):
        if not value.strip().startswith("None") and f"Controls: {name}" not in table:
            problems.append(f"Acceptance: give a line \"Controls: {name}\", with the test that shows it")

    # Warnings: a test with no assertion, and a large change.
    for path in test_files:
        source = root / path
        if not source.is_file():
            continue
        lines = source.read_text(encoding="utf-8", errors="replace").splitlines()
        for name in names:
            start = next((index for index, line in enumerate(lines) if re.search(rf"\b{re.escape(name)}\b", line)), None)
            if start is None:
                continue
            body = []
            for line in lines[start + 1:start + 60]:
                if any(other != name and re.search(rf"\b{re.escape(other)}\b", line) for other in names):
                    break
                body.append(line)
            if not any(ASSERTION.search(line) for line in body):
                warnings.append(f"{path}: {name} has no assertion that compares a result with a value")
    code = sum(count for name, count in files if not TEST_PATH.search(name) and not name.endswith(TEXT_FILES))
    tests = sum(count for name, count in files if TEST_PATH.search(name))
    print(f"SIZE {code} code lines, {tests} test lines")
    if code > MAX_CODE_LINES:
        warnings.append(f"SIZE FLAG: {code} changed lines of code. More than {MAX_CODE_LINES} lines means the task was too large")
    return problems, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("handback")
    parser.add_argument("--task", required=True)
    parser.add_argument("--session")
    parser.add_argument("--base")
    parser.add_argument("--root", default=".")
    args = parser.parse_args()

    # Read the files.
    try:
        fields = read_fields(Path(args.handback).read_text(encoding="utf-8"))
        task_text = Path(args.task).read_text(encoding="utf-8")
        session = Path(args.session) if args.session else None
        if session and not session.is_file():
            raise OSError(f"no session file: {session}")
    except OSError as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 2

    # Check the result and its fields.
    result = fields.get("Result", "")
    tier_match = TIER_LINE.search(task_text)
    tier = tier_match.group(1) if tier_match else ""
    problems: list[str] = []
    warnings: list[str] = []
    if result not in RESULTS:
        problems.append(f"Result: give one of {', '.join(RESULTS)}")
    if result in ("Question", "Escalated") and not task_quotes(fields.get("Gap", ""), task_text):
        problems.append("Gap: quote 3 or more words of the task, in double quotes. The quote must be in the task")
    try:
        if result == "Question":
            problems += check_question(fields, task_text)
        elif result == "Escalated":
            problems += check_claim(fields, session)
        elif result == "Done":
            problems += check_done(tier, Path(args.root), args.base)
            if args.base:
                found, warnings = check_tests(fields, task_text, Path(args.root), args.base)
                problems += found
            elif tier not in WEAK_TIERS:
                problems.append("give --base: a Done result needs the protected test check")
    except OSError as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 2

    # Report.
    for warning in warnings:
        print(f"WARN {warning}")
    for problem in problems:
        print(f"FAIL {problem}")
    print("HAND-BACK CHECK: PASS" if not problems else f"HAND-BACK CHECK: {len(problems)} failures. Reject the hand-back.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
