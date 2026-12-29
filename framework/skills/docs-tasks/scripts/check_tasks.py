#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Check task maps and task files for the facts that a developer needs to start coding.

Usage: check_tasks.py <docs-folder> [--root <repository root>] [--new-choices [--task <ID>]] [--since <commit>]
                      [--sync-map] [--handoff-base <commit> --task <ID>]

For each feature folder in <docs-folder>/milestones/milestone-<number>/:
- The task has the mandatory core sections. Conditional requirements are checked from its Type, security requirements, interface paths, compiled target, and other project facts.
For each feature folder in <docs-folder>/milestones/milestone-<number>/:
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
- **Type:** is feature, bugfix, refactor, spike, or migration, with the lines that the type needs.
- **Controls** has each line. A line is a fact, or "None." with a reason when Changes names a route,
  a form, a query, a login, a secret, or an outside call. No general security phrases.
  The **Data** line is filled when Changes names a Personal or Secret field of the feature spec.
  The **Accessibility** line and the **Patterns:** line are present when Changes names an interface file.
- A task that covers a [security] requirement lists an S ID of the SEC document in **Covers**.
- **Keep working** paths exist. **Acceptance tests** has a **Run:** line that names this task's tests.
  The test file exists for a Ready task. Each **Kind:** is example, property, browser, or visual.
- A property test is necessary for a task with an S ID in **Covers**, a task that covers a [security]
  requirement, and a t3 or t4 task whose **Invariants:** line is not "None.". A t3 or t4 task has an
  **Invariants:** line. A filled Controls line alone does not make a property test necessary.
- The Covers, Tier, and Status cells of each map row agree with the task file (a warning).
- A Done task has a **Done record:** line with a date and a commit.

--since <commit> fails each task file that was Done at <commit> and changed after it. A Done task is a frozen record.

--sync-map copies Status, Covers, and Tier from each task file into its task map row, then runs the checks.
Before a task file exists, the map row is the source of truth. After that, the task file header is.
The script never changes a task file. It does not change Covers in an Approved or Done map, because that
is a change of scope: it reports the difference. One exception: it copies an added S ID whose SEC case
covers an R ID of the same row. It reports each conflict and each value that is not
correct, and does not choose a value. A second run makes no change.

--new-choices lists choices tagged "new" or without a tag. A choice tagged "local" is not listed.
Repeat --task to select the tasks in a batch.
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
import subprocess
import sys

FEATURE_ID = r"[A-Z][A-Z0-9]*-\d{3}"
FOLDER = re.compile(rf"^({FEATURE_ID})-[a-z0-9]+(?:-[a-z0-9]+)*$")
TASK_FILE = re.compile(rf"^({FEATURE_ID}-T\d{{2,}})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
TASK_ID = re.compile(rf"{FEATURE_ID}-T\d{{2,}}")
ITEM = re.compile(rf"^\*\*({FEATURE_ID}-[RQS]\d{{2,}})\*\*(.*)$")
FIELD = re.compile(r"^\*\*([A-Za-z ]+):\*\*\s*(.*)$")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
CODE_SPAN = re.compile(r"`([^`]+)`")
QUOTED = re.compile(r"\"[^\"]*\"")
NUMBERED = re.compile(r"^\d+\.\s")
MINUTES = re.compile(r"(\d+)\s*min(?:ute(?:s)?)?")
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
            "Errors", "Controls", "Acceptance tests", "Keep working", "Not in this task", "Questions")

# Task types and the header lines that each type needs. See references/write.md.
TYPES = ("feature", "bugfix", "refactor", "spike", "migration")
TYPE_FIELDS = {
    "bugfix": ("Defect",),
    "refactor": ("Behavior change",),
    "spike": ("Question to answer", "Time box", "Output"),
    "migration": ("Rollback", "Backup"),
}
DEFECT_REF = re.compile(rf"{FEATURE_ID}-D\d{{2,}}|#\d+")
COMMIT = re.compile(r"\b[0-9a-f]{7,40}\b")

# Controls. See references/write.md, "Controls".
CONTROL_LINES = ("Access", "Input", "Output", "Data", "Limits")
CONTROL_FIELD = re.compile(r"^\*\*(Access|Input|Output|Data|Limits|Accessibility):\*\*\s*(.*)$")
TRIGGER = re.compile(
    r"\b(route|routes|controller|endpoint|form|upload|query|queries|login|logout|permission|session|"
    r"secret|token|password|api key|http|webhook|request)\b", re.IGNORECASE)
GENERIC_SECURITY = re.compile(
    r"best practices?|secure coding|make (?:it|sure (?:it|the code) is) secure|be secure|"
    r"follow (?:security|owasp)|security standards|industry standards?", re.IGNORECASE)
INTERFACE_FILE = re.compile(
    r"(\.(?:blade\.php|vue|jsx|tsx|svelte|html|twig|erb|xib|storyboard)$)|"
    r"(/(?:views|components|templates|pages|screens)/)|((?:View|Screen|Window)\.swift$)", re.IGNORECASE)
SENSITIVE = ("Personal", "Secret")
PATTERN_ID = re.compile(r"[A-Z][A-Z0-9]*-P\d{2,}")
KINDS = ("example", "property", "browser", "visual")
INVARIANT_TIERS = ("t3", "t4")  # A task on these tiers states its invariants on an **Invariants:** line.
KIND_LINE = re.compile(r"Kind:\**\s*`?(\w+)`?")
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
        self.new_choices: list[tuple[str, str]] = []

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
    estimate = task.fields.get("Estimate", "").strip().rstrip(".")
    if estimate != "Unknown" and not MINUTES.fullmatch(estimate):
        report.add(task.strict, task.path, "**Estimate:** must give minutes or Unknown.")
    current_state = [line.strip() for _, line in task.sections.get("Current state", [])]
    if current_state == ["None. New project."] and TASK_ID.search(task.fields.get("Depends on", "")):
        report.add(task.strict, task.path, "the first scaffold cannot have a task dependency")
    if task.strict and not DATE.search(task.fields.get("Ready check", "")):
        report.add(True, task.path, f"status is {task.status} but **Ready check:** has no reader and date")
    record = task.fields.get("Done record", "")
    if task.status == "Done" and not (DATE.search(record) and COMMIT.search(record)):
        report.add(True, task.path, "status is Done but **Done record:** has no date and commit")
    check_type(task, report)
    check_questions(task, report)


# Check the **Type:** line and the header lines that the type needs. See references/write.md.
def check_type(task: Task, report: Report) -> None:
    """A missing type is a failure for a Ready task. Each type adds its own lines."""
    kind = task.fields.get("Type", "").strip().rstrip(".")
    if kind not in TYPES:
        report.add(task.strict, task.path, f"**Type:** must be one of {', '.join(TYPES)}")
        return
    for name in TYPE_FIELDS.get(kind, ()):
        if not task.fields.get(name, "").strip():
            report.add(task.strict, task.path, f"a {kind} task needs a **{name}:** line")
    if kind == "bugfix" and task.fields.get("Defect") and not DEFECT_REF.search(task.fields["Defect"]):
        report.add(task.strict, task.path, "**Defect:** must give a defect ID, such as JAMES-004-D01, or a GitHub issue, such as #42")
    if kind == "refactor" and task.fields.get("Behavior change", "").strip() not in ("", "None."):
        report.add(task.strict, task.path, "a refactor task has **Behavior change:** None. Put a behavior change in its own task")
    rollback = task.fields.get("Rollback", "")
    if kind == "migration" and rollback.lower().startswith("cannot undo") and not DATE.search(rollback):
        report.add(task.strict, task.path, "**Rollback:** Cannot undo needs the owner's approval with a date")
    if kind == "migration":
        examples = " ".join(text for _, text in task.sections.get("Data and examples", [])).lower()
        if "before" not in examples or "after" not in examples:
            report.add(task.strict, task.path, "a migration task gives the rows before and after in \"## Data and examples\"")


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
    sids = re.findall(rf"{FEATURE_ID}-S\d{{2,}}", task.fields.get("Covers", ""))
    for sid in sids:
        if sid not in cases:
            report.add(True, task.path, f"covers {sid}, which is not in the SEC document")
    if any("[security]" in requirements.get(rid, "") for rid in covers) and not sids:
        report.add(task.strict, task.path, "covers a [security] requirement but **Covers:** lists no S ID of the SEC document")
    for dep in TASK_ID.findall(task.fields.get("Depends on", "")):
        if dep not in task_ids:
            report.add(True, task.path, f"depends on {dep}, which is not in any task map")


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


# Return the reason that the task needs a property test, or "" when example tests can be enough.
# See references/write.md, "Acceptance tests". The reviewer uses the same rule in references/ready.md.
def property_reason(task: Task, requirements: dict[str, str]) -> str:
    covers = task.fields.get("Covers", "")
    if re.search(rf"{FEATURE_ID}-S\d{{2,}}", covers):
        return "the task has an S ID in **Covers**"
    if any("[security]" in requirements.get(rid, "") for rid in re.findall(rf"{FEATURE_ID}-R\d{{2,}}", covers)):
        return "the task covers a [security] requirement"
    tier = TIER.match(task.fields.get("Tier", "").strip())
    invariants = task.fields.get("Invariants", "").strip()
    if tier and tier.group(1) in INVARIANT_TIERS and invariants and not invariants.startswith("None"):
        return f"the task is {tier.group(1)} and has an **Invariants:** line"
    return ""


# A t3 or t4 task states its invariants, or "None." with a reason. See references/write.md, "Acceptance tests".
def check_invariants(task: Task, report: Report) -> None:
    tier = TIER.match(task.fields.get("Tier", "").strip())
    if task.fields.get("Type", "").strip().rstrip(".") == "spike" or not tier or tier.group(1) not in INVARIANT_TIERS:
        return
    value = task.fields.get("Invariants")
    if value is None:
        report.add(task.strict, task.path, f"a {tier.group(1)} task needs an **Invariants:** line: each rule about money, "
                   "counts, permissions, or dates that must always be true, or \"None.\" with a reason")
    elif value.strip() in ("None", "None."):
        report.add(task.strict, task.path, "**Invariants:** None. needs a reason")


def acceptance_test_files(task: Task) -> list[str]:
    return [span for _, text in task.sections.get("Acceptance tests", [])
            if "Test file:" in text for span in CODE_SPAN.findall(text)]


# Check the acceptance tests: the Then values, the Run line, the kinds, and the test file.
def check_tests(task: Task, root: Path, requirements: dict[str, str], report: Report) -> None:
    """A value is a code span, a number, or a quoted string. A spike has no acceptance tests."""
    if task.fields.get("Type", "").strip().rstrip(".") == "spike":
        return
    lines = task.sections.get("Acceptance tests", [])
    test_files = acceptance_test_files(task)
    run = next((text for _, text in lines if text.startswith("**Run:**")), "")
    if not run:
        report.add(task.strict, task.path, "\"## Acceptance tests\" has no **Run:** line with the command for this task's tests")
    else:
        test_names = [span for _, text in lines if NUMBERED.match(text) for span in CODE_SPAN.findall(text)[:1]]
        names = [Path(name).stem for name in test_files] + test_names
        if names and not any(name in run for name in names):
            report.add(task.strict, task.path, "**Run:** must name this task's test file or test names, not the whole test suite")
    for name in test_files:
        if task.strict and not (root / name).exists():
            report.add(True, task.path, f"test file {name} does not exist. The task author writes the tests with the task file")
    kinds = [match.group(1) for _, text in lines for match in [KIND_LINE.search(text)] if match]
    for kind in kinds:
        if kind not in KINDS:
            report.add(task.strict, task.path, f"test kind {kind} must be one of {', '.join(KINDS)}")
    reason = property_reason(task, requirements)
    if reason and "property" not in kinds:
        report.add(task.strict, task.path, f"{reason}, so it needs a property test "
                   "(Kind: property) for its rule that must always be true")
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
        if any((KIND_LINE.search(text) or [None, ""])[1] == "property" for _, text in test):
            continue  # A property test states its rule in words, with no single value.
        then = [text for _, text in test if "Then:" in text]
        if not then:
            report.add(task.strict, f"{task.path}:{number}", "test has no \"Then:\" line")
        elif not any(re.search(r"`|\d|\"", text.split("Then:", 1)[1]) for text in then):
            report.add(task.strict, f"{task.path}:{number}", "\"Then:\" has no exact value: give a number, a quoted text, or a code value")


# Check that each repository path in Current state and Changes exists.
def check_paths(task: Task, root: Path, report: Report) -> None:
    """A path is a code span with a slash and no space. Routes start with a slash and are skipped."""
    for name in ("Current state", "Changes", "Keep working"):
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
    """A source is "new", "local", a feature spec or QA ID, a task ID, a decision ID, a design document ID, or a file in the repository."""
    for name in TAGGED_SECTIONS:
        for number, line in task.sections.get(name, []):
            if not line.lstrip().startswith("- "):
                continue
            where = f"{task.path}:{number}"
            tag = SOURCE.search(line)
            if not tag:
                report.add(False, where, "design choice without a source tag, such as [src: new]")
                report.new_choices.append((task.tid, f"{where}: (no tag) {line.strip()[:150]}"))
                continue
            for source in (item.strip() for item in tag.group(1).split(",")):
                if source == "local":
                    continue  # A local choice belongs to the developer. The design check does not review it.
                if source == "new":
                    report.new_choices.append((task.tid, f"{where}: {line.strip()[:160]}"))
                elif source in requirements or source in cases or source in map_ids:
                    continue
                elif DESIGN_ID.match(source):
                    pattern = f"{DESIGN_ID.match(source).group(1)}-*/{source}.md"
                    found = list((docs / "milestones").glob(f"milestone-[0-9]*/{pattern}"))
                    if not found:
                        report.add(task.strict, where, f"source {source}: no design document in docs/milestones/")

                    # A design that is not Approved or Done is not a resolved source. The design check reviews the choice.
                    # Read only the first status line: the one in the header.
                    elif not ((status := re.search(r"^\*\*Status:\*\*\s*(\w+)", found[0].read_text(encoding="utf-8"), re.MULTILINE))
                              and status.group(1) in ("Approved", "Done")):
                        report.new_choices.append((task.tid, f"{where}: {line.strip()[:160]} (design {source} is not Approved)"))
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


# Read the Controls lines of a task: name -> value.
def read_controls(task: Task) -> dict[str, str]:
    controls = {}
    for _, line in task.sections.get("Controls", []):
        match = CONTROL_FIELD.match(line.strip())
        if match:
            controls[match.group(1)] = match.group(2).strip()
    return controls


# Check the Controls section, the Patterns line, and the sensitive fields. See references/write.md, "Controls".
def check_controls(task: Task, controls: dict[str, str], sensitive: set[str], patterns: dict[str, str],
                   report: Report) -> None:
    """Each line is a fact, or "None." with a reason. Exact controls only: no general security phrases."""
    if task.fields.get("Type", "").strip().rstrip(".") == "spike":
        return
    changes = " ".join(text for _, text in task.sections.get("Changes", []))
    triggered = TRIGGER.search(QUOTED.sub("", changes))
    interface = any(INTERFACE_FILE.search(span) for span in CODE_SPAN.findall(changes))
    names = CONTROL_LINES + (("Accessibility",) if interface else ())
    for name in names:
        value = controls.get(name)
        if value is None:
            report.add(task.strict, task.path, f"\"## Controls\" has no **{name}:** line")
        elif value in ("None", "None.") and triggered:
            report.add(task.strict, task.path, f"**{name}:** None. needs a reason: Changes names "
                       f"\"{triggered.group(0)}\". Give the control, or write why there is none")
    for name, value in controls.items():
        generic = GENERIC_SECURITY.search(value)
        if generic:
            report.add(task.strict, task.path, f"**{name}:** \"{generic.group(0)}\" is a general reminder. "
                       "Give the exact control and its values")
    touched = sorted(field for field in sensitive if re.search(rf"\b{re.escape(field)}\b", changes))
    if touched and controls.get("Data", "None").startswith("None"):
        report.add(task.strict, task.path, f"Changes names {touched[0]}, a Personal or Secret field. "
                   "Give the **Data:** control for it")
    pattern_line = task.fields.get("Patterns", "")
    if interface and not pattern_line:
        report.add(task.strict, task.path, "Changes names an interface file: add a **Patterns:** line with the "
                   "register IDs, or None.")
    for pid in PATTERN_ID.findall(pattern_line):
        if pid not in patterns:
            report.add(True, task.path, f"pattern {pid} is not in docs/project/patterns.md")
        elif patterns[pid] == "Replaced":
            report.add(True, task.path, f"pattern {pid} is Replaced. Use the entry that replaces it")


# Read the Personal and Secret field names from the Data table of the feature spec.
def read_sensitive(path: Path) -> set[str]:
    if not path.is_file():
        return set()
    fields, section = set(), ""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        elif section == "Data" and line.startswith("|"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if cells and cells[-1] in SENSITIVE:
                fields.update(CODE_SPAN.findall(cells[0]))
    return fields


# Read the pattern register index: ID -> status.
def read_patterns(docs: Path) -> dict[str, str]:
    path = docs / "project" / "patterns.md"
    if not path.is_file():
        return {}
    patterns = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and PATTERN_ID.fullmatch(cells[0]):
            patterns[cells[0]] = cells[2]
    return patterns


# A Done task is a frozen record. Fail each task file that was Done at the commit and changed after it.
def check_frozen(since: str, root: Path, report: Report) -> None:
    result = subprocess.run(["git", "diff", "--name-only", f"{since}..HEAD"], cwd=root,
                            capture_output=True, text=True, check=False)
    if result.returncode != 0:
        report.add(True, "--since", result.stderr.strip() or f"git diff {since}..HEAD failed")
        return
    for name in result.stdout.splitlines():
        if "/tasks/" not in name or not name.endswith(".md"):
            continue
        old = subprocess.run(["git", "show", f"{since}:{name}"], cwd=root, capture_output=True, text=True, check=False)
        if re.search(r"^\*\*Status:\*\*\s*Done", old.stdout, re.M):
            report.add(True, name, "the task was Done and changed later. A Done task is a frozen record: "
                       "write a new task for the change")


def check_handoff_base(base: str, selected: list[str], tasks: list[Task], root: Path, report: Report) -> None:
    """Check that the developer's base commit contains each protected test file."""
    result = subprocess.run(["git", "rev-parse", "--verify", "--end-of-options", f"{base}^{{commit}}"],
                            cwd=root, capture_output=True, text=True, check=False)
    if result.returncode:
        report.add(True, "--handoff-base", f"{base} is not a Git commit")
        return
    commit = result.stdout.strip()
    by_id = {task.tid: task for task in tasks}
    for task_id in dict.fromkeys(selected):
        task = by_id.get(task_id)
        if task is None:
            report.add(True, "--task", f"unknown task {task_id}")
            continue
        if task.status != "Ready":
            report.add(True, task.path, "the task must be Ready before the developer handoff")
            continue
        for name in dict.fromkeys(acceptance_test_files(task)):
            tree = subprocess.run(["git", "--literal-pathspecs", "ls-tree", "-z", "--full-tree", commit, "--", name],
                                  cwd=root, capture_output=True, text=True, check=False)
            if tree.returncode or not tree.stdout.startswith(("100644 blob ", "100755 blob ")):
                report.add(True, task.path, f"protected test file {name} is missing from handoff base {commit}")


# Check one feature's task map and task files.
def read_map(path: Path) -> dict[str, set[str]]:
    """Return each task row and its dependency IDs."""
    if not path.is_file():
        return {}
    dependencies: dict[str, set[str]] = {}
    dependency_column: int | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("|"):
            dependency_column = None
            continue
        cells = [cell.strip().strip("`") for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if cells[0] == "Task" and "Depends on" in cells:
            dependency_column = cells.index("Depends on")
        elif dependency_column is not None and TASK_ID.fullmatch(cells[0]):
            links = cells[dependency_column] if dependency_column < len(cells) else ""
            dependencies[cells[0]] = set(TASK_ID.findall(links))
    return dependencies


def check_dependency_cycles(dependencies: dict[str, set[str]], owners: dict[str, Path], report: Report) -> None:
    """Check dependencies across task maps, including maps with no task files yet."""
    for task_id, direct in sorted(dependencies.items()):
        for target in sorted(direct - dependencies.keys()):
            report.add(True, owners[task_id], f"{task_id} depends on {target}, which is not in any task map")
        remaining = list(direct)
        seen: set[str] = set()
        while remaining:
            target = remaining.pop()
            if target == task_id:
                report.add(True, owners[task_id], f"{task_id} is in a task dependency cycle")
                break
            if target not in seen:
                seen.add(target)
                remaining.extend(dependencies.get(target, ()))


# The fields that the task map repeats from the task file header. See references/plan.md, "Keep the map in step".
SYNC_FIELDS = ("Covers", "Tier", "Status")
ITEM_ID = re.compile(rf"{FEATURE_ID}-[RQS]\d{{2,}}")
CELL_SPLIT = re.compile(r"(?<!\\)\|")


@dataclass
class MapSync:
    """The result of comparing one task map with its task files."""

    lines: list[str]  # The map lines after the changes, with their line ends.
    changes: list[tuple[str, str]] = field(default_factory=list)  # (where, what changes) for each changed cell.
    scope: list[tuple[str, str]] = field(default_factory=list)  # (where, message): a Covers change in an Approved map.
    problems: list[tuple[bool, str, str]] = field(default_factory=list)  # (failure, where, message).


# Return the value that the map cell must hold for one field, or None when the task file value is not correct.
def header_value(name: str, value: str) -> str | None:
    if name == "Status":
        return value if value in STATUSES else None
    if name == "Tier":
        match = TIER.match(value)
        return match.group(1) if match else None
    ids = ITEM_ID.findall(value)
    return ", ".join(dict.fromkeys(ids)) if ids else None


# Return True when the map cell already holds the value. Spaces, code marks, and the order of IDs do not count.
def same_value(name: str, cell: str, value: str) -> bool:
    text = cell.strip().strip("`").strip()
    if name == "Covers":
        return set(ITEM_ID.findall(text)) == set(ITEM_ID.findall(value))
    if name == "Tier":
        match = TIER.match(text)
        return bool(match) and match.group(1) == value
    return text == value


# Return the new text of one cell. Keep the spaces around the value, and the code marks around a single value.
def new_cell(cell: str, value: str) -> str:
    text = cell.strip()
    lead = cell[:len(cell) - len(cell.lstrip())] or " "
    trail = cell[len(cell.rstrip()):] or " "
    mark = "`" if len(text) > 1 and text.startswith("`") and text.endswith("`") and text.count("`") == 2 else ""
    return f"{lead}{mark}{value}{mark}{trail}"


# Read the SEC document of a feature: S ID -> the requirement IDs on the **Covers:** line of that case.
def sec_covers(path: Path) -> dict[str, set[str]]:
    covers: dict[str, set[str]] = {}
    if not path.is_file():
        return covers
    current = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        match = ITEM.match(line)
        if match:
            current = match.group(1)
        elif current and line.startswith("**Covers:**"):
            covers.setdefault(current, set()).update(re.findall(rf"{FEATURE_ID}-R\d{{2,}}", line))
    return covers


# Return True when the task file only adds S IDs whose SEC cases cover an R ID of the same row.
def only_security_cases_added(cell: str, value: str, security: dict[str, set[str]]) -> bool:
    """An added S ID tests a requirement that the row already covers, so it is not a change of scope."""
    in_map, in_task = set(ITEM_ID.findall(cell)), set(ITEM_ID.findall(value))
    added = in_task - in_map
    rids = {item for item in in_task if re.search(r"-R\d{2,}$", item)}
    return (bool(added) and in_map <= in_task
            and all(re.search(r"-S\d{2,}$", item) and security.get(item, set()) & rids for item in added))


# Compare the Covers, Tier, and Status cells of each map row with the task file header.
def plan_map_sync(map_path: Path, task_paths: dict[str, list[Path]], approved: bool) -> MapSync:
    """The task file wins for Status and Tier. Covers changes only in a Draft map: in an Approved or Done map
    a new R or Q ID, or a removed ID, is a change of scope, so it is reported. An added S ID whose SEC case
    covers an R ID of the same row is copied. A row with no task file stays as it is."""
    security = sec_covers(map_path.with_name(map_path.name.replace("-TASKS.md", "-SEC.md")))
    lines = map_path.read_text(encoding="utf-8").splitlines(keepends=True)
    result = MapSync(lines)
    columns: dict[str, int] = {}
    rows: dict[str, list[tuple[int, dict[str, int]]]] = defaultdict(list)  # Task ID -> (line index, columns).
    for index, line in enumerate(lines):
        if not line.lstrip().startswith("|"):
            columns = {}
            continue
        cells = [cell.strip().strip("`") for cell in CELL_SPLIT.split(line.strip().strip("|"))]
        if cells[0] == "Task":
            columns = {name: cells.index(name) for name in SYNC_FIELDS if name in cells}
            for name in SYNC_FIELDS:
                if name not in columns:
                    result.problems.append((False, f"{map_path}:{index + 1}", f"the task table has no {name} column, "
                                            f"so --sync-map does not copy {name}"))
        elif TASK_ID.fullmatch(cells[0]) and cells[0] in task_paths:
            rows[cells[0]].append((index, columns))

    # Change each cell that does not agree with its task file. Report each conflict, and do not choose a value.
    for tid in sorted(rows):
        if len(rows[tid]) > 1:
            result.problems.append((True, map_path, f"{tid} has {len(rows[tid])} rows in the map. Keep one row"))
            continue
        if len(task_paths[tid]) > 1:
            result.problems.append((True, map_path, f"{tid} has {len(task_paths[tid])} task files. Keep one file"))
            continue
        index, table = rows[tid][0]
        task = parse_task(task_paths[tid][0], tid)
        line = lines[index]
        parts = CELL_SPLIT.split(line)
        count = len(parts) - (2 if line.rstrip().endswith("|") else 1)  # The number of cells in the row.
        where = f"{map_path}:{index + 1}"
        for name, column in table.items():
            value = header_value(name, task.fields.get(name, "").strip())
            if value is None:
                result.problems.append((task.strict, task.path, f"**{name}:** is missing or not correct, so "
                                        f"--sync-map cannot copy it to {map_path.name}"))
                continue
            if column >= count:
                result.problems.append((True, where, f"the {tid} row has no {name} cell"))
                continue
            cell = parts[column + 1]
            if same_value(name, cell, value):
                continue
            if name == "Covers" and approved and not only_security_cases_added(cell, value, security):
                result.scope.append((where, f"{tid} Covers is {cell.strip()} in the map and {value} in the task file. "
                                     "The map is Approved, so this is a change of scope: get the owner's approval, "
                                     "then change the map and add a row to its Changes table"))
                continue
            parts[column + 1] = new_cell(cell, value)
            result.changes.append((where, f"{tid} {name} {cell.strip()} -> {value}"))
        lines[index] = "|".join(parts)
    return result


# Return the task files of one feature folder: task ID -> paths. Two paths for one ID is a conflict.
def task_files(folder: Path) -> dict[str, list[Path]]:
    found: dict[str, list[Path]] = defaultdict(list)
    for path in sorted((folder / "tasks").glob("*.md")) if (folder / "tasks").is_dir() else []:
        name = TASK_FILE.match(path.name)
        if name:
            found[name.group(1)].append(path)
    return found


# Copy Status, Covers, and Tier from the task files into each task map. Write a map only when it changes.
def sync_maps(features_dir: Path, report: Report, folders: list[Path] | None = None) -> list[str]:
    """Returns one line for each changed cell. Task files never change."""
    changes: list[str] = []
    for folder in folders if folders is not None else sorted(p for p in features_dir.iterdir() if p.is_dir()):
        match = FOLDER.match(folder.name)
        map_path = folder / f"{match.group(1)}-TASKS.md" if match else None
        if not map_path or not map_path.is_file():
            continue
        approved = bool(re.search(r"^\*\*Status:\*\*\s*(Approved|Done)", map_path.read_text(encoding="utf-8"), re.M))
        planned = plan_map_sync(map_path, task_files(folder), approved)
        for failed, where, message in planned.problems:
            report.add(failed, where, message)
        for where, message in planned.scope:
            report.add(True, where, message)
        if planned.changes:
            map_path.write_text("".join(planned.lines), encoding="utf-8")
            changes += [f"{where}: {message}" for where, message in planned.changes]
    return changes


def check_feature(folder: Path, fid: str, root: Path, report: Report, docs: Path,
                  map_ids: set[str], project_ids: set[str]) -> list[Task]:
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
    requirements = read_items(folder / f"{fid}-FEATURE.md")
    cases = {**read_items(folder / f"{fid}-QA.md"), **read_items(folder / f"{fid}-SEC.md")}
    sensitive = read_sensitive(folder / f"{fid}-FEATURE.md")
    patterns = read_patterns(docs)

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
        check_links(task, requirements, cases, project_ids, report)
        check_tier(task, requirements, report)
        check_invariants(task, report)
        check_controls(task, read_controls(task), sensitive, patterns, report)
        check_tests(task, root, requirements, report)
        check_paths(task, root, report)
        check_sources(task, requirements, cases, project_ids, root, docs, report)
        check_vague(task, report)

    # The map repeats Status, Covers, and Tier from each task file. Warn when they do not agree.
    planned = plan_map_sync(map_path, task_files(folder), map_approved)
    for where, message in planned.changes:
        report.add(False, where, f"the map does not agree with the task file: {message}. "
                   "Run check_tasks.py with --sync-map")
    for where, message in planned.scope:
        report.add(False, where, message)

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
        for section, lines in task.sections.items():
            if section == "Requirements":
                continue
            for _, line in lines:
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
    parser.add_argument("--task", action="append", default=[], help="select a task for --new-choices or --handoff-base")
    parser.add_argument("--since", help="fail each task file that was Done at this commit and changed after it")
    parser.add_argument("--handoff-base", help="check that the selected Ready task's test files are committed at this base")
    parser.add_argument("--sync-map", action="store_true",
                        help="copy Status, Covers, and Tier from each task file into its task map row, then check")
    args = parser.parse_args()
    if args.handoff_base and not args.task:
        parser.error("--handoff-base needs at least one --task")
    if args.handoff_base and (args.sync_map or args.new_choices or args.since):
        parser.error("--handoff-base is a separate check")
    milestones_dir = Path(args.docs) / "milestones"
    if not milestones_dir.is_dir():
        print(f"TASKS: no folder {milestones_dir}", file=sys.stderr)
        return 2
    folders = list(milestones_dir.glob("milestone-[0-9]*/*"))
    folders = sorted(p for p in folders if p.is_dir())

    report = Report()
    if args.handoff_base:
        paths: dict[str, list[Path]] = defaultdict(list)
        for folder in folders:
            if folder.is_dir() and FOLDER.match(folder.name):
                for task_id, files in task_files(folder).items():
                    if task_id in args.task:
                        paths[task_id].extend(files)
        selected = []
        for task_id, files in paths.items():
            if len(files) == 1:
                selected.append(parse_task(files[0], task_id))
            else:
                report.add(True, "--task", f"{task_id} has more than one task file")
        check_handoff_base(args.handoff_base, args.task, selected, Path(args.root), report)
        for failure in report.failures:
            print(f"FAIL {failure}", file=sys.stderr)
        print(f"HANDOFF BASE: {len(selected)} tasks; {len(report.failures)} failures.")
        return 1 if report.failures else 0
    if args.sync_map:
        sync_report = Report()
        changes = sync_maps(milestones_dir, sync_report, folders)
        for change in changes:
            print(f"SYNC {change}")
        print(f"SYNC: {len(changes)} map cells changed; {len(sync_report.failures)} conflicts.")
        report.failures += sync_report.failures
        report.warnings += sync_report.warnings
    tasks: list[Task] = []
    maps: dict[Path, tuple[str, set[str]]] = {}
    dependencies: dict[str, set[str]] = {}
    owners: dict[str, Path] = {}
    for folder in folders:
        match = FOLDER.match(folder.name)
        if match:
            fid = match.group(1)
            map_path = folder / f"{fid}-TASKS.md"
            rows = read_map(map_path)
            maps[folder] = (fid, set(rows))
            for task_id, targets in rows.items():
                if not task_id.startswith(fid + "-"):
                    report.add(True, map_path, f"{task_id} is not a task of {fid}")
                    continue
                owners[task_id] = map_path
                dependencies[task_id] = targets
    project_ids = set(dependencies)
    for folder, (fid, ids) in maps.items():
        tasks += check_feature(folder, fid, Path(args.root), report, Path(args.docs), ids, project_ids)
    for task in tasks:
        if task.tid in dependencies:
            dependencies[task.tid].update(TASK_ID.findall(task.fields.get("Depends on", "")))
    check_dependency_cycles(dependencies, owners, report)
    check_repeats(tasks, report)
    if args.since:
        check_frozen(args.since, Path(args.root), report)

    report.warnings = [warning for warning in report.warnings if warning not in report.failures]
    for failure in report.failures:
        print(f"FAIL {failure}", file=sys.stderr)
    for warning in report.warnings:
        print(f"WARN {warning}", file=sys.stderr)
    if args.new_choices:
        missing = set(args.task) - {task.tid for task in tasks}
        if missing:
            print(f"FAIL unknown task IDs for --new-choices: {', '.join(sorted(missing))}", file=sys.stderr)
            return 1
        choices = [choice for task_id, choice in report.new_choices if not args.task or task_id in args.task]
        for choice in choices:
            print(f"NEW {choice}")
        if choices:
            print(f"NEW CHOICES: {len(choices)}.")
        else:
            print("NEW CHOICES: 0. The design check needs no model call.")
    print(f"TASKS: {len(tasks)} tasks; {len(report.failures)} failures; {len(report.warnings)} warnings.")
    return 1 if report.failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
