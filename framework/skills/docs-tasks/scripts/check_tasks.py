#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Check task maps and task files for the facts that a developer needs to start coding.

Usage: check_tasks.py <docs-folder> [--root <repository root>] [--new-choices]

For each feature folder in <docs-folder>/features:
- A task file in tasks/ has a correct name, title, status, and each section.
- Covers, Automates, and Depends on point to real IDs.
- Each covered requirement's text is copied into the task.
- Each acceptance test gives exact values.
- Each path in Current state and Changes exists, or is marked "(new)" or "added by <task ID>".
- No word hides a missing fact, such as "applicable" or "as needed".
- The map lists each task, and the tasks cover each requirement.
- The same text is not copied into 3 or more task files.
- The **Tier:** is t0 to t4. A task that covers a [security] requirement is t3 or t4.
  Without a **Tier:**, the coordinator uses t2, so the checker warns.
- Each list item in Changes and Errors ends with a source tag, such as [src: JAMES-004-R01, new].
  A missing tag is a warning. A source that does not exist is a failure. See references/write.md.

--new-choices lists each design choice that is tagged "new" or has no tag, for the design check in references/ready.md.
When the list is empty, the design check needs no model call.

A problem in a Draft task is a warning. In a Ready, In progress, or Done task it is a failure.

Exit codes: 0 = no failures, 1 = failures, 2 = no features folder.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
import re
import sys

FEATURE_ID = r"[A-Z][A-Z0-9]*-\d{3}"
FOLDER = re.compile(rf"^({FEATURE_ID})-[a-z0-9]+(?:-[a-z0-9]+)*$")
TASK_FILE = re.compile(rf"^({FEATURE_ID}-T\d{{2,}})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
TASK_ID = re.compile(rf"{FEATURE_ID}-T\d{{2,}}")
ITEM = re.compile(rf"^\*\*({FEATURE_ID}-[RQ]\d{{2,}})\*\*(.*)$")
FIELD = re.compile(r"^\*\*([A-Za-z ]+):\*\*\s*(.*)$")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
CODE_SPAN = re.compile(r"`([^`]+)`")
QUOTED = re.compile(r"\"[^\"]*\"")
NUMBERED = re.compile(r"^\d+\.\s")
MINUTES = re.compile(r"(\d+)\s*min")
TIER = re.compile(r"^(t[0-4])\b")
SOURCE = re.compile(r"\[src:\s*([^\]]+)\]")
ADR_ID = re.compile(r"^[A-Z][A-Z0-9]*-ADR-\d{3}$")
DESIGN_ID = re.compile(r"^([A-Z][A-Z0-9]*-\d{3})-DESIGN$")
TAGGED_SECTIONS = ("Changes", "Errors")

DEFAULT_TIER = "t2"  # The tier that the coordinator uses for a task without a **Tier:** line.
SECURITY_TIERS = ("t3", "t4")  # The lowest tier for a [security] task is t3. The tier rules choose t4.
STATUSES = ("Draft", "Ready", "In progress", "Done", "Retired")
STRICT = ("Ready", "In progress", "Done")
QUESTION_ENTRY = re.compile(r"^\*\*Q\d+\*\*")  # An answered question: see references/tiers.md.
MAX_QUESTIONS = 2
SECTIONS = ("Goal", "Requirements", "Current state", "Changes", "Data and examples",
            "Errors", "Acceptance tests", "Not in this task", "Questions")
MAX_MINUTES = 60
MAX_TESTS = 4
REPEAT_FILES = 3
REPEAT_MIN_LENGTH = 40

# Each pattern means that the author did not write the fact. See references/write.md.
VAGUE = re.compile(
    r"\b(applicable|relevant|appropriate|as needed|if needed|where needed|necessary|"
    r"ordinary|proper|suitable|etc\.?|the approved|confirm\b.*\bbefore coding)\b",
    re.IGNORECASE,
)


@dataclass
class Task:
    """One task file: header fields, sections, and its path."""

    path: Path
    tid: str
    title: str = ""
    purpose: str | None = None  # The first line after the title, when it is not a field or a heading.
    fields: dict[str, str] = field(default_factory=dict)
    sections: dict[str, list[tuple[int, str]]] = field(default_factory=dict)
    prose: list[tuple[int, str]] = field(default_factory=list)

    @property
    def status(self) -> str:
        """Returns the status field."""
        return self.fields.get("Status", "")

    @property
    def strict(self) -> bool:
        """A task that a developer can start, or has started, must pass each check."""
        return self.status in STRICT


# Collects failures and warnings for the summary.
class Report:
    """Collects failures and warnings."""

    # Start with empty lists.
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.warnings: list[str] = []
        self.new_choices: list[str] = []

    # Record one finding.
    def add(self, failed: bool, where: object, message: str) -> None:
        """Records one finding as a failure or a warning."""
        (self.failures if failed else self.warnings).append(f"{where}: {message}")


# Read the bold item IDs of one feature spec or QA document, with their text.
def read_items(path: Path) -> dict[str, str]:
    """Returns item ID -> text for each **ID** line."""
    if not path.is_file():
        return {}
    items = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = ITEM.match(line)
        if match:
            items[match.group(1)] = match.group(2)
    return items


# Read one task file into header fields, sections, and prose lines.
def parse_task(path: Path, tid: str) -> Task:
    """Splits the task file. Prose lines exclude fenced code, so code examples are not checked as text."""
    task = Task(path, tid)
    section = ""
    fence = ""
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        marker = line.strip()[:3]
        if marker in ("```", "~~~"):
            fence = "" if fence == marker else (fence or marker)
            continue
        if fence:
            continue
        if line.startswith("# ") and not task.title:
            task.title = line[2:].strip()
        elif line.startswith("## "):
            section = line[3:].strip()
            task.sections.setdefault(section, [])
        elif not section and FIELD.match(line):
            name, value = FIELD.match(line).groups()
            task.fields[name] = value.strip()
        elif section and line.strip():
            task.sections[section].append((number, line))
            task.prose.append((number, line))
    task.purpose = purpose_line(path.read_text(encoding="utf-8"))
    return task


# Return the first line after the title, or "" when that line is a field or a heading.
def purpose_line(text: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    title = next((index for index, line in enumerate(lines) if line.startswith("# ")), None)
    if title is None or title + 1 >= len(lines) or lines[title + 1].startswith(("**", "#")):
        return ""
    return lines[title + 1]


# Check the title, status, header fields, and section list of one task.
def check_header(task: Task, report: Report) -> None:
    """Checks the parts of the task that do not depend on other documents."""
    if not task.title.startswith(f"{task.tid}:"):
        report.add(True, task.path, f"title must start with \"{task.tid}:\"")
    if task.status not in STATUSES:
        report.add(True, task.path, f"status must be one of {', '.join(STATUSES)}")
    if not task.purpose:
        report.add(False, task.path, "no purpose line: put one line after the title that says the result of the task")
    for name in SECTIONS:
        if name not in task.sections:
            report.add(True, task.path, f"no \"## {name}\" section")
        elif not task.sections[name]:
            report.add(task.strict, task.path, f"\"## {name}\" is empty")
    minutes = MINUTES.search(task.fields.get("Estimate", ""))
    if minutes is None:
        report.add(task.strict, task.path, "no **Estimate:** in minutes")
    elif int(minutes.group(1)) > MAX_MINUTES:
        report.add(False, task.path, f"estimate is {minutes.group(1)} min; split the task by result")
    if task.strict and not DATE.search(task.fields.get("Ready check", "")):
        report.add(True, task.path, f"status is {task.status} but **Ready check:** has no reader and date")
    check_questions(task, report)


# A Ready task has no open question. An answered question from the build stays as history. See references/tiers.md.
def check_questions(task: Task, report: Report) -> None:
    """**Questions** is "None.", or only **Q1** and **Q2** entries, each with an Answer line."""
    lines = [text.strip() for _, text in task.sections.get("Questions", [])]
    if lines == ["None."]:
        return
    entries: list[list[str]] = []
    for line in lines:
        if QUESTION_ENTRY.match(line):
            entries.append([line])
        elif entries:
            entries[-1].append(line)
        elif task.strict:
            report.add(True, task.path, f"status is {task.status} but **Questions** has an open question: {line[:60]}")
            return
    if len(entries) > MAX_QUESTIONS:
        report.add(True, task.path, f"**Questions** has {len(entries)} questions. The maximum is {MAX_QUESTIONS}: raise the tier")
    for entry in entries:
        if task.strict and not any(line.startswith("Answer") for line in entry):
            report.add(True, task.path, f"status is {task.status} but {entry[0][:8]} has no Answer line")


# Check that Covers, Automates, and Depends on point to real IDs, and that the requirement text is copied.
def check_links(task: Task, requirements: dict[str, str], cases: dict[str, str],
                task_ids: set[str], report: Report) -> None:
    """Checks the task's links to the feature spec, the QA document, and other tasks."""
    covers = re.findall(rf"{FEATURE_ID}-R\d{{2,}}", task.fields.get("Covers", ""))
    if not covers:
        report.add(True, task.path, "**Covers:** lists no requirement ID")
    copied = " ".join(text for _, text in task.sections.get("Requirements", []))
    for rid in covers:
        if rid not in requirements:
            report.add(True, task.path, f"covers {rid}, which is not in the feature spec")
        elif rid not in copied:
            report.add(task.strict, task.path, f"copy the text of {rid} into \"## Requirements\"")
    for qid in re.findall(rf"{FEATURE_ID}-Q\d{{2,}}", task.fields.get("Automates", "")):
        if qid not in cases:
            report.add(True, task.path, f"automates {qid}, which is not in the QA document")
    for dep in TASK_ID.findall(task.fields.get("Depends on", "")):
        if dep not in task_ids:
            report.add(True, task.path, f"depends on {dep}, which is not in the task map")


# Check the model tier. A task that covers a [security] requirement must be t3. See references/tiers.md.
def check_tier(task: Task, requirements: dict[str, str], report: Report) -> None:
    """A missing tier is a warning, because the coordinator uses t2. A wrong tier fails a Ready task."""
    value = task.fields.get("Tier", "").strip()
    match = TIER.match(value)
    if not value:
        report.add(False, task.path, f"no **Tier:**; the coordinator uses {DEFAULT_TIER}. Add t0, t1, t2, t3, or t4")
    elif not match:
        report.add(task.strict, task.path, f"**Tier:** \"{value[:20]}\" must start with t0, t1, t2, t3, or t4")
        return
    tier = match.group(1) if match else DEFAULT_TIER
    covers = re.findall(rf"{FEATURE_ID}-R\d{{2,}}", task.fields.get("Covers", ""))
    secure = [rid for rid in covers if "[security]" in requirements.get(rid, "")]
    if secure and tier not in SECURITY_TIERS:
        report.add(task.strict, task.path,
                   f"covers [security] requirement {secure[0]} but **Tier:** is {tier}; use t3, "
                   f"or t4 for the code that enforces the control")


# Check that each acceptance test has a Then line with an exact value.
def check_tests(task: Task, report: Report) -> None:
    """A value is a code span, a number, or a quoted string."""
    tests: list[list[tuple[int, str]]] = []
    for number, line in task.sections.get("Acceptance tests", []):
        if NUMBERED.match(line):
            tests.append([(number, line)])
        elif tests:
            tests[-1].append((number, line))
    if not tests:
        report.add(task.strict, task.path, "\"## Acceptance tests\" has no numbered test")
        return
    if len(tests) > MAX_TESTS:
        report.add(False, task.path, f"{len(tests)} acceptance tests; more than {MAX_TESTS} means the task does too much")
    for test in tests:
        number = test[0][0]
        then = [text for _, text in test if "Then:" in text]
        if not then:
            report.add(task.strict, f"{task.path}:{number}", "test has no \"Then:\" line")
        elif not any(re.search(r"`|\d|\"", text.split("Then:", 1)[1]) for text in then):
            report.add(task.strict, f"{task.path}:{number}", "\"Then:\" has no exact value: give a number, a quoted text, or a code value")


# Check that each repository path in Current state and Changes exists.
def check_paths(task: Task, root: Path, report: Report) -> None:
    """A path is a code span with a slash and no space. Routes start with a slash and are skipped."""
    for name in ("Current state", "Changes"):
        for number, line in task.sections.get(name, []):
            if "(new)" in line or re.search(r"added by " + TASK_ID.pattern, line):
                continue
            for span in CODE_SPAN.findall(line):
                if "/" not in span or " " in span or span.startswith("/") or "://" in span or "(" in span:
                    continue
                if not (root / span.split("::")[0]).exists():
                    report.add(task.strict, f"{task.path}:{number}",
                               f"path {span} does not exist; mark it \"(new)\" or \"added by <task ID>\"")


# Check the source tag of each design choice: each list item in Changes and Errors.
def check_sources(task: Task, requirements: dict[str, str], cases: dict[str, str], map_ids: set[str],
                  root: Path, docs: Path, report: Report) -> None:
    """A source is "new", a feature spec or QA ID, a task ID, a decision ID, a design document ID, or a file in the repository."""
    for name in TAGGED_SECTIONS:
        for number, line in task.sections.get(name, []):
            if not line.lstrip().startswith("- "):
                continue
            where = f"{task.path}:{number}"
            tag = SOURCE.search(line)
            if not tag:
                report.add(False, where, "design choice without a source tag, such as [src: new]")
                report.new_choices.append(f"{where}: (no tag) {line.strip()[:150]}")
                continue
            for source in (item.strip() for item in tag.group(1).split(",")):
                if source == "new":
                    report.new_choices.append(f"{where}: {line.strip()[:160]}")
                elif source in requirements or source in cases or source in map_ids:
                    continue
                elif DESIGN_ID.match(source):
                    found = list((docs / "features").glob(f"{DESIGN_ID.match(source).group(1)}-*/{source}.md"))
                    if not found:
                        report.add(task.strict, where, f"source {source}: no design document in docs/features/")

                    # A design that is not Approved or Done is not a resolved source. The design check reviews the choice.
                    # Read only the first status line: the one in the header.
                    elif not ((status := re.search(r"^\*\*Status:\*\*\s*(\w+)", found[0].read_text(encoding="utf-8"), re.MULTILINE))
                              and status.group(1) in ("Approved", "Done")):
                        report.new_choices.append(f"{where}: {line.strip()[:160]} (design {source} is not Approved)")
                elif ADR_ID.match(source):
                    if not list((docs / "project" / "decisions").glob(f"{source}-*.md")):
                        report.add(task.strict, where, f"source {source}: no decision record in docs/project/decisions/")
                elif source.startswith(("/", "\\")) or ".." in Path(source).parts:
                    report.add(task.strict, where, f"source {source}: give a path in the repository")
                elif not (root / source).exists():
                    report.add(task.strict, where, f"source {source} does not exist: give a feature spec, QA, task, or decision ID, a file, or new")


# Check for words that hide a missing fact. Code spans and quoted text are skipped.
def check_vague(task: Task, report: Report) -> None:
    """Reports each vague word once per line."""
    for number, line in task.prose:
        text = QUOTED.sub("", CODE_SPAN.sub("", line))
        match = VAGUE.search(text)
        if match:
            report.add(task.strict, f"{task.path}:{number}",
                       f"\"{match.group(0)}\" hides a fact; write the list, the path, or the condition")


# Check one feature's task map and task files.
def check_feature(folder: Path, fid: str, root: Path, report: Report, docs: Path) -> list[Task]:
    """Returns the tasks of the feature, for the repeated-text check."""
    tasks_dir = folder / "tasks"
    map_path = folder / f"{fid}-TASKS.md"
    if not tasks_dir.is_dir() and not map_path.is_file():
        return []
    if not map_path.is_file():
        report.add(True, folder, f"tasks/ exists but there is no {fid}-TASKS.md map")
        return []

    # Read the map, the feature spec, and the QA document.
    map_text = map_path.read_text(encoding="utf-8")
    map_approved = bool(re.search(r"^\*\*Status:\*\*\s*(Approved|Done)", map_text, re.M))
    map_ids = set(TASK_ID.findall(map_text))
    requirements = read_items(folder / f"{fid}-FEATURE.md")
    cases = read_items(folder / f"{fid}-QA.md")

    # Read and check each task file.
    tasks: list[Task] = []
    for path in sorted(tasks_dir.glob("*.md")) if tasks_dir.is_dir() else []:
        name = TASK_FILE.match(path.name)
        if not name or not name.group(1).startswith(fid + "-"):
            report.add(True, path, f"file name must be {fid}-T<NN>-<description>.md")
            continue
        task = parse_task(path, name.group(1))
        tasks.append(task)
        if task.tid not in map_ids:
            report.add(True, path, f"{task.tid} is not in {map_path.name}")
        if task.strict and not map_approved:
            report.add(True, path, f"status is {task.status} but the task map is not Approved")
        check_header(task, report)
        check_links(task, requirements, cases, map_ids, report)
        check_tier(task, requirements, report)
        check_tests(task, report)
        check_paths(task, root, report)
        check_sources(task, requirements, cases, map_ids, root, docs, report)
        check_vague(task, report)

    # Each requirement that is not retired is covered by the map.
    for rid, text in requirements.items():
        if "-R" in rid and "[retired]" not in text and rid not in map_text:
            report.add(map_approved, map_path, f"no task covers {rid}")
    return tasks


# Find prose lines that 3 or more task files share. Shared rules go in AGENTS.md.
def check_repeats(tasks: list[Task], report: Report) -> None:
    """Reports each repeated line once."""
    files: dict[str, set[Path]] = defaultdict(set)
    for task in tasks:
        for _, line in task.prose:
            text = line.strip()
            if len(text) >= REPEAT_MIN_LENGTH and not text.startswith(("|", "**")):
                files[text].add(task.path)
    for text, paths in files.items():
        if len(paths) >= REPEAT_FILES:
            report.add(False, f"{len(paths)} task files", f"same text; move it to AGENTS.md: {text[:60]}")


# Read the arguments, run the checks, and print the summary.
def main() -> int:
    """Checks the task documents and prints the findings."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("docs", nargs="?", default="docs")
    parser.add_argument("--root", default=".", help="repository root, for path checks")
    parser.add_argument("--new-choices", action="store_true", help="list each design choice tagged new")
    args = parser.parse_args()
    features_dir = Path(args.docs) / "features"
    if not features_dir.is_dir():
        print(f"TASKS: no folder {features_dir}", file=sys.stderr)
        return 2

    report = Report()
    tasks: list[Task] = []
    for folder in sorted(p for p in features_dir.iterdir() if p.is_dir()):
        match = FOLDER.match(folder.name)
        if match:
            tasks += check_feature(folder, match.group(1), Path(args.root), report, Path(args.docs))
    check_repeats(tasks, report)

    for failure in report.failures:
        print(f"FAIL {failure}", file=sys.stderr)
    for warning in report.warnings:
        print(f"WARN {warning}", file=sys.stderr)
    if args.new_choices:
        for choice in report.new_choices:
            print(f"NEW {choice}")
        print(f"NEW CHOICES: {len(report.new_choices)}." + (" The design check needs no model call." if not report.new_choices else ""))
    print(f"TASKS: {len(tasks)} tasks; {len(report.failures)} failures; {len(report.warnings)} warnings.")
    return 1 if report.failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
