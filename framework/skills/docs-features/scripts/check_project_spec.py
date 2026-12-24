#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Check the project spec, docs/project/PROJECT.md, and its links to the other documents.

Usage: check_project_spec.py <docs-folder>
The docs folder contains README.md (the index), project/PROJECT.md, milestones/, and intake/.

The checks:
- Sections, header lines, IDs, and the fields of goals, non-goals, assumptions, risks, and open items.
- An Approved spec has no "(proposed)" marker, no blocking open item, a pre-mortem date, and an accessibility quality target.
- The feature map: ranks, goal and constraint IDs, dependencies, loops, and the same features as the index.
- Each feature has a milestone in the Milestones table (a failure for an Approved spec).
- The milestone size: milestone 1 stays inside 125 percent of the features, requirements, and tasks on the
  **Milestone 1 size:** line. Tasks count from the task maps and the task files.
- Each goal has a feature. Each feature spec has a **Goals:** line. No feature spec is Approved before the spec.
- A feature spec agrees with the feature map about goals and direct prerequisites (warnings).
- Each quality target has a QA or SEC case (warning). QA and SEC references to goals and assumptions must exist.
- The review: a Done feature in the index after the last review (warning).
- Intake files that are not in Sources (a warning, and a failure for an Approved spec).
- Decision records: an Accepted record has a **Stated in:** link, and that section links back.
- Readable sections: no code text or file paths, and no vague words (warnings).

Exit codes: 0 = no failures, 1 = failures, 2 = no docs/project/PROJECT.md.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path
import re
import sys

SECTIONS = ("Summary", "Problem", "Users and stakeholders", "Goals", "Non-goals", "Constraints", "Quality targets",
            "Feature map", "Milestones", "Assumptions", "Risks", "Open items", "Glossary", "Sources", "Changes")
OPTIONAL_SECTIONS = {"Data and threat summary"}
NEVER_NONE = ("Summary", "Problem", "Users and stakeholders", "Goals", "Constraints")
READABLE = ("Summary", "Problem", "Users and stakeholders", "Goals", "Non-goals", "Feature map")
STATUSES = ("Draft", "Approved", "Done", "Retired")
RISK_TYPES = ("value", "usability", "feasibility", "viability", "security")
GOAL_FIELDS = ("Measure", "Target", "Method")
VAGUE = ("fast", "easy", "user-friendly", "intuitive", "seamless", "robust", "quickly", "etc.", "as needed")
SOLUTION_WORDS = ("build", "add", "create", "make", "implement")

PROJECT_ITEM = re.compile(r"^\*\*([A-Z][A-Z0-9]*)-([GCNO])(\d{2,})\*\*(.*)$")
PROJECT_ID = re.compile(r"\b[A-Z][A-Z0-9]*-[GCNO]\d{2,}\b")
VERIFICATION_ID = re.compile(r"\b[A-Z][A-Z0-9]*-[AGN]\d{2,}\b")
ASSUMPTION_ID = re.compile(r"[A-Z][A-Z0-9]*-A\d{2,}")
RELATED_LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
RELATED_SECTION = re.compile(r"^## Related[ \t]*\n(.*?)(?=^## |\Z)", re.M | re.S)
FEATURE_ID = re.compile(r"\b[A-Z][A-Z0-9]*-\d{3}\b")
FIELD = re.compile(r"^\*\*([A-Za-z][A-Za-z0-9 -]*):\*\*\s*(.*)$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ANY_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
PROJECT_CODE = re.compile(r"^\*\*Project code:\*\*\s*([A-Z][A-Z0-9]*)", re.MULTILINE)
LINK_TARGET = re.compile(r"\]\([^)]*\)")
FILE_PATH = re.compile(r"\b[\w.-]+/[\w./-]*\.[A-Za-z]{1,5}\b")
SIZE = re.compile(r"(\d+)\s+(feature|requirement|task)s?\b", re.IGNORECASE)
SIZE_KINDS = ("feature", "requirement", "task")
ACCESSIBILITY = re.compile(r"accessib|WCAG|screen reader|VoiceOver|keyboard", re.IGNORECASE)
STATED_IN = re.compile(r"^\*\*Stated in:\*\*\s*\[[^\]]*\]\(([^)#]+)[^)]*\)(?:,\s*\"([^\"]+)\")?", re.MULTILINE)


@dataclass
class Spec:
    """The parts of PROJECT.md that the checks use."""

    path: Path
    header: dict[str, str] = field(default_factory=dict)
    sections: dict[str, list[str]] = field(default_factory=dict)
    items: dict[str, str] = field(default_factory=dict)          # Item ID -> text after the ID.
    fields: dict[str, dict[str, str]] = field(default_factory=dict)  # Item ID -> field name -> value.
    section_of: dict[str, str] = field(default_factory=dict)     # Item ID -> section name.


# Collects failures and warnings for the summary.
class Report:
    """Collects failures and warnings."""

    # Start with empty lists.
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.warnings: list[str] = []

    # Record one failure or warning.
    def add(self, failed: bool, where: object, message: str) -> None:
        (self.failures if failed else self.warnings).append(f"{where}: {message}")


# Read PROJECT.md into header lines, sections, items, and the fields of each item.
def parse_spec(path: Path, report: Report) -> Spec:
    """The header is the field lines before the first "## " heading. A field line after an item belongs to that item."""
    spec = Spec(path)
    section, item = "", ""
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if line.startswith("## "):
            section, item = line[3:].strip(), ""
            spec.sections[section] = []
            continue
        match = FIELD.match(line)
        if not section:
            if match:
                spec.header.setdefault(match.group(1), match.group(2).strip())
            continue
        spec.sections[section].append(line)
        found = PROJECT_ITEM.match(line)
        if found:
            item = f"{found.group(1)}-{found.group(2)}{found.group(3)}"
            if item in spec.items:
                report.add(True, f"{path}:{number}", f"duplicate ID {item}")
            spec.items[item], spec.section_of[item], spec.fields[item] = found.group(4).strip(), section, {}
        elif match and item:
            spec.fields[item][match.group(1)] = match.group(2).strip()
    return spec


# Return the lines of a section that have text, without the spaces at each end.
def content(spec: Spec, section: str) -> list[str]:
    return [line.strip() for line in spec.sections.get(section, []) if line.strip()]


# Return the body rows of the first table in a section, as dictionaries keyed by the header cells.
def table_rows(spec: Spec, section: str) -> list[dict[str, str]]:
    lines = [line.strip() for line in spec.sections.get(section, []) if line.strip().startswith("|")]
    if len(lines) < 2:
        return []
    header = [cell.strip() for cell in lines[0].strip("|").split("|")]
    rows = []
    for line in lines[2:]:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        rows.append(dict(zip(header, cells + [""] * (len(header) - len(cells)))))
    return rows


# Return True when an item is retired or closed.
def inactive(text: str) -> bool:
    return "[retired]" in text or "[closed]" in text


# Return True when the spec is Approved or Done.
def approved(spec: Spec) -> bool:
    return spec.header.get("Status", "").split(" ")[0] in ("Approved", "Done")


# Check the header lines: status, approval, owner, and the review lines.
def check_header(spec: Spec, report: Report) -> None:
    status = spec.header.get("Status", "").split(" ")[0]
    if status not in STATUSES:
        report.add(True, spec.path, f"**Status:** must be one of {', '.join(STATUSES)}")
    if approved(spec) and not ANY_DATE.search(spec.header.get("Approved by", "")):
        report.add(True, spec.path, f"status is {status} but **Approved by:** has no name and date")
    if not spec.header.get("Owner", "").strip("[] "):
        report.add(True, spec.path, "no **Owner:** line: name the one person who decides")
    if not DATE.match(spec.header.get("Last review", "")):
        report.add(True, spec.path, "**Last review:** must be a date: YYYY-MM-DD")
    if "Done at last review" not in spec.header:
        report.add(True, spec.path, "no **Done at last review:** line")


# Check that each section is present, in order, and not empty.
def check_sections(spec: Spec, report: Report) -> None:
    """An empty section is a failure. "None." shows that the author thought about it."""
    for name in SECTIONS:
        if name not in spec.sections:
            report.add(True, spec.path, f"no \"## {name}\" section")
            continue
        lines = content(spec, name)
        if not lines:
            report.add(True, spec.path, f"section \"{name}\" is empty: write \"None.\" when there is nothing")
        elif lines == ["None."] and name in NEVER_NONE:
            report.add(True, spec.path, f"section \"{name}\" cannot be \"None.\"")
    for name in spec.sections:
        if name not in SECTIONS and name not in OPTIONAL_SECTIONS:
            report.add(False, spec.path, f"section \"{name}\" is not in the template")


# Check the project code and the section of each item ID.
def check_ids(spec: Spec, code: str | None, report: Report) -> None:
    home = {"G": "Goals", "C": "Constraints", "N": "Quality targets", "O": "Open items"}
    for item, section in spec.section_of.items():
        if code and not item.startswith(code + "-"):
            report.add(True, spec.path, f"{item} does not use the project code {code}")
        letter = item.rsplit("-", 1)[1][0]
        if section != home[letter]:
            report.add(True, spec.path, f"{item} is in \"{section}\"; {letter} items go in \"{home[letter]}\"")


# Check the fields of each goal and each open item.
def check_items(spec: Spec, report: Report) -> None:
    """A goal is an outcome with a measure. An open item says if it blocks the approval."""
    for item, text in spec.items.items():
        if inactive(text):
            continue
        if "-G" in item:
            check_goal(spec, item, text, report)
        if "-O" in item and spec.fields[item].get("Blocking", "").lower() not in ("yes", "no"):
            report.add(True, spec.path, f"{item} needs **Blocking:** yes or no")


# Check that one goal has each field, a number in its target, and reads as an outcome.
def check_goal(spec: Spec, item: str, text: str, report: Report) -> None:
    """The spec has no deadlines. A **By:** line from an earlier version is not checked, and it can be removed."""
    fields = spec.fields[item]
    for name in GOAL_FIELDS:
        if not fields.get(name, "").strip("[] "):
            report.add(True, spec.path, f"{item} has no **{name}:** line")
    if fields.get("Target") and not re.search(r"\d", fields["Target"]):
        report.add(True, spec.path, f"{item} **Target:** has no number")
    if text.split(" ", 1)[0].lower() in SOLUTION_WORDS:
        report.add(False, spec.path, f"{item} reads like a feature, not an outcome: \"{text[:40]}\"")


# Check the rows of the non-goal, assumption, and risk tables.
def check_tables(spec: Spec, report: Report) -> None:
    for row in table_rows(spec, "Non-goals"):
        if not row.get("Reason"):
            report.add(True, spec.path, f"non-goal \"{row.get('Non-goal', '')[:40]}\" has no reason")
    for row in table_rows(spec, "Assumptions"):
        if inactive(row.get("ID", "")) or inactive(row.get("Assumption", "")):
            continue
        if not row.get("Test"):
            report.add(True, spec.path, f"assumption \"{row.get('Assumption', '')[:40]}\" needs a test")
    for row in table_rows(spec, "Risks"):
        risk = row.get("Risk", "")[:40]
        if row.get("Type", "").lower() not in RISK_TYPES:
            report.add(True, spec.path, f"risk \"{risk}\" type must be one of {', '.join(RISK_TYPES)}")
        if not row.get("Owner") or not row.get("Plan"):
            report.add(True, spec.path, f"risk \"{risk}\" needs an owner and a plan")


# Check the rules for an Approved spec: the pre-mortem, the proposed values, and the blocking open items.
def check_approval(spec: Spec, report: Report) -> None:
    """Each of these is a failure for an Approved spec and a warning for a Draft."""
    strict = approved(spec)
    premortem = next((FIELD.match(line).group(2) for line in spec.sections.get("Risks", [])
                      if line.startswith("**Pre-mortem:**")), "")
    if not DATE.match(premortem.strip()):
        report.add(strict, spec.path, "**Pre-mortem:** has no date: do the pre-mortem before the approval")
    risks = [line for line in content(spec, "Risks") if not line.startswith("**Pre-mortem:**")]
    if risks == ["None."] and not DATE.match(premortem.strip()):
        report.add(True, spec.path, "Risks is \"None.\" but no pre-mortem was done")
    proposed = sum(line.lower().count("(proposed)") for lines in spec.sections.values() for line in lines)
    if proposed:
        report.add(strict, spec.path, f"{proposed} value(s) are marked (proposed): the owner must accept or change each one")
    for item, text in spec.items.items():
        if "-O" in item and not inactive(text) and spec.fields[item].get("Blocking", "").lower() == "yes":
            report.add(strict, spec.path, f"blocking open item {item} is not closed")

    # Accessibility is a baseline for each app, not an option. Do not ask the owner whether to include it.
    if not any("-N" in item and not inactive(text) and ACCESSIBILITY.search(text) for item, text in spec.items.items()):
        report.add(strict, spec.path, "no quality target for accessibility: it is a required baseline for each app")


# Warn about code text, file paths, and vague words in the sections that a person who does not code reads.
def check_readable(spec: Spec, report: Report) -> None:
    for section in READABLE:
        for line in spec.sections.get(section, []):
            check_readable_line(spec, section, line, report)


# Warn about code text, a file path, or a vague word in one line. The target of a link is not read.
def check_readable_line(spec: Spec, section: str, line: str, report: Report) -> None:
    text = LINK_TARGET.sub("]", line)
    if "`" in text or FILE_PATH.search(text):
        report.add(False, spec.path, f"\"{section}\" has code text or a file path: \"{line.strip()[:50]}\"")
    for word in VAGUE:
        if re.search(rf"(?<![\w-]){re.escape(word)}(?![\w-])", text, re.IGNORECASE):
            report.add(False, spec.path, f"\"{section}\" uses the vague word \"{word}\": give a number or a fact")


# Read the feature map. Return feature ID -> (rank, serves, depends on).
def read_map(spec: Spec, report: Report) -> dict[str, tuple[int, list[str], list[str]]]:
    features: dict[str, tuple[int, list[str], list[str]]] = {}
    ranks: set[int] = set()
    for row in table_rows(spec, "Feature map"):
        found = FEATURE_ID.search(row.get("Feature", ""))
        if not found:
            report.add(True, spec.path, f"feature map row has no feature ID: \"{row.get('Feature', '')}\"")
            continue
        fid = found.group(0)
        rank = int(row["Rank"]) if row.get("Rank", "").isdigit() else 0
        if rank < 1 or rank in ranks:
            report.add(True, spec.path, f"{fid} rank must be a whole number, 1 or more, and unique")
        ranks.add(rank)
        features[fid] = (rank, PROJECT_ID.findall(row.get("Serves", "")), FEATURE_ID.findall(row.get("Depends on", "")))
    return features


# Check the goal and constraint IDs, the dependencies, and the loops of the feature map.
def check_map(spec: Spec, features: dict, report: Report) -> None:
    """A feature that depends on a feature with a higher rank number makes that feature come first."""
    active = {item for item, text in spec.items.items() if not inactive(text)}
    for fid, (rank, serves, depends) in features.items():
        if not serves:
            report.add(True, spec.path, f"{fid} serves no goal or constraint")
        for target in serves:
            if target not in active or target.rsplit("-", 1)[1][0] not in "GC":
                report.add(True, spec.path, f"{fid} serves {target}, which is not an active goal or constraint")
        for other in depends:
            if other not in features:
                report.add(True, spec.path, f"{fid} depends on {other}, which is not in the feature map")
            elif features[other][0] > rank:
                report.add(False, spec.path, f"{fid} (rank {rank}) depends on {other} (rank {features[other][0]}): {other} comes first")
    for fid in features:
        if depends_on_itself(fid, features):
            report.add(True, spec.path, f"{fid} is in a dependency loop")
    served = {target for _, serves, _ in features.values() for target in serves}
    for item in sorted(active):
        if "-G" in item and item not in served:
            report.add(approved(spec), spec.path, f"no feature serves {item}")


# Check that each feature in the map has a milestone, and that each milestone is in the Milestones table.
def check_milestones(spec: Spec, report: Report) -> None:
    """A feature with no milestone is a warning for a Draft and a failure for an Approved spec."""
    milestone_rows = table_rows(spec, "Milestones")
    names = {row.get("Milestone", "").strip() for row in milestone_rows}
    if milestone_rows and milestone_rows[0].get("Milestone", "").strip() != "1":
        report.add(approved(spec), spec.path, "the first milestone must be 1")
    for name in names:
        if name and not re.fullmatch(r"[1-9][0-9]*", name):
            report.add(approved(spec), spec.path, f"milestone must be a positive number: {name}")
    for row in table_rows(spec, "Feature map"):
        milestone = row.get("Milestone", "").strip()
        if milestone and milestone not in names:
            report.add(True, spec.path, f"feature map milestone \"{milestone}\" is not in the Milestones table")
        elif not milestone:
            found = FEATURE_ID.search(row.get("Feature", ""))
            label = found.group(0) if found else row.get("Feature", "")[:30]
            report.add(approved(spec), spec.path, f"{label} has no milestone: put each feature in a milestone")
        found = FEATURE_ID.search(row.get("Feature", ""))
        if found and re.fullmatch(r"[1-9][0-9]*", milestone):
            docs = spec.path.parent.parent
            for feature in feature_paths(docs, f"{found.group(0)}-*/*-FEATURE.md"):
                if feature.parent.parent.name != f"milestone-{milestone}":
                    report.add(True, feature, f"feature belongs in milestone-{milestone}")


# Return the features of milestone 1: the first row of the Milestones table.
def milestone_one(spec: Spec) -> list[str]:
    """When the Milestones table has no rows, each feature with no milestone is in milestone 1."""
    rows = table_rows(spec, "Milestones")
    first = rows[0].get("Milestone", "").strip() if rows else ""
    features = []
    for row in table_rows(spec, "Feature map"):
        found = FEATURE_ID.search(row.get("Feature", ""))
        if found and row.get("Milestone", "").strip() == first:
            features.append(found.group(0))
    return features


# Return the task IDs of one feature's task map: task ID -> True when the map row is Retired.
def map_tasks(path: Path, fid: str) -> dict[str, bool]:
    """The map is planned before the task files. A row with no task file yet still counts."""
    tasks: dict[str, bool] = {}
    status = -1
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("|"):
            status = -1
            continue
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if cells[0] == "Task":
            status = cells.index("Status") if "Status" in cells else -1
        elif re.fullmatch(rf"{re.escape(fid)}-T\d{{2,}}", cells[0]):
            tasks[cells[0]] = 0 <= status < len(cells) and cells[status].startswith("Retired")
    return tasks


# Count the active requirements and tasks of one feature.
def feature_paths(docs: Path, pattern: str) -> list[Path]:
    """Find feature documents under numbered milestones."""
    return sorted((docs / "milestones").glob(f"milestone-[0-9]*/{pattern}"))


def feature_size(docs: Path, fid: str) -> tuple[int, int]:
    """A task counts when its map row or its task file exists. A retired requirement, and a task that is Retired
    in its map row or its task file, do not count."""
    requirement = re.compile(rf"^\*\*{re.escape(fid)}-R\d{{2,}}\*\*")
    requirements = 0
    for path in feature_paths(docs, f"{fid}-*/{fid}-FEATURE.md"):
        lines = path.read_text(encoding="utf-8").splitlines()
        requirements += sum(1 for line in lines if requirement.match(line) and "[retired]" not in line)
    retired: dict[str, bool] = {}
    for path in feature_paths(docs, f"{fid}-*/{fid}-TASKS.md"):
        retired.update(map_tasks(path, fid))
    for path in feature_paths(docs, f"{fid}-*/tasks/{fid}-T*.md"):
        found = re.match(rf"{re.escape(fid)}-T\d{{2,}}", path.name)
        if found:
            gone = bool(re.search(r"^\*\*Status:\*\*\s*Retired", path.read_text(encoding="utf-8"), re.MULTILINE))
            retired[found.group(0)] = retired.get(found.group(0), False) or gone
    return requirements, sum(1 for gone in retired.values() if not gone)


# Check the size of milestone 1 against the **Milestone 1 size:** line.
def check_size(docs: Path, spec: Spec, report: Report) -> None:
    """More than 125 percent of a number on the line is a failure. The owner removes work or approves a new
    milestone size. The milestone size counts work. It is not the run limit of the coordinator."""
    size = {kind.lower(): int(number) for number, kind in SIZE.findall(spec.header.get("Milestone 1 size", ""))}
    if set(size) != set(SIZE_KINDS):
        report.add(approved(spec), spec.path,
                   "**Milestone 1 size:** must give the number of features, requirements, and tasks")
    features = milestone_one(spec)
    sizes = [feature_size(docs, fid) for fid in features]
    counts = {"feature": len(features), "requirement": sum(item[0] for item in sizes), "task": sum(item[1] for item in sizes)}
    for kind, limit in size.items():
        if counts[kind] * 4 > limit * 5:
            report.add(True, spec.path, f"milestone 1 has {counts[kind]} {kind}s, more than 125 percent of the milestone "
                       f"size of {limit}: show the owner the counts")


# Return True when a feature can reach itself through its dependencies.
def depends_on_itself(start: str, features: dict) -> bool:
    seen: set[str] = set()
    waiting = list(features[start][2])
    while waiting:
        current = waiting.pop()
        if current == start:
            return True
        if current in seen or current not in features:
            continue
        seen.add(current)
        waiting.extend(features[current][2])
    return False


# Read the index: the project code, and feature ID -> (name, status).
def read_index(docs: Path, report: Report) -> tuple[str | None, dict[str, tuple[str, str]]]:
    index = docs / "README.md"
    if not index.is_file():
        report.add(True, index, "no index file")
        return None, {}
    text = index.read_text(encoding="utf-8")
    code = PROJECT_CODE.search(text)
    features: dict[str, tuple[str, str]] = {}
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")] if line.strip().startswith("|") else []
        found = FEATURE_ID.search(cells[0]) if cells else None
        if found and len(cells) >= 3:
            features[found.group(0)] = (cells[1], cells[2])
    return (code.group(1) if code else None), features


# Check that the feature map and the index list the same features, and check the review lines.
def check_index(spec: Spec, features: dict, index: dict, report: Report) -> None:
    """The map has the plan. The index has the status. Each feature is in both."""
    for fid in sorted(set(features) - set(index)):
        report.add(True, spec.path, f"{fid} is in the feature map but not in docs/README.md")
    for fid in sorted(set(index) - set(features)):
        report.add(True, spec.path, f"{fid} is in docs/README.md but not in the feature map")
    names = {FEATURE_ID.search(row.get("Feature", "")).group(0): row.get("Name", "")
             for row in table_rows(spec, "Feature map") if FEATURE_ID.search(row.get("Feature", ""))}
    for fid, (name, _) in index.items():
        if fid in names and names[fid] != name:
            report.add(False, spec.path, f"{fid} name is \"{names[fid]}\" in the map and \"{name}\" in the index")
    reviewed = set(FEATURE_ID.findall(spec.header.get("Done at last review", "")))
    for fid, (_, status) in sorted(index.items()):
        if status.startswith("Done") and fid not in reviewed:
            report.add(False, spec.path, f"{fid} is Done but not on **Done at last review:**: review the spec")


# Read the direct feature prerequisites from the Related table.
def related_dependencies(docs: Path, path: Path, text: str) -> set[str] | None:
    """Return None when the spec does not yet have a Related section."""
    section = RELATED_SECTION.search(text)
    if section is None:
        return None
    feature_folders = {p.parent.resolve() for p in feature_paths(docs, "*/*-FEATURE.md")}
    dependencies: set[str] = set()
    for line in section[1].splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if len(cells) < 2 or cells[1].strip("`") != "Depends on":
            continue
        for target in RELATED_LINK.findall(cells[0]):
            if target.startswith(("#", "http://", "https://", "mailto:", "/")):
                continue
            link = (path.parent / target.split("#", 1)[0]).resolve()
            for folder in feature_folders:
                feature = re.match(rf"{FEATURE_ID.pattern}(?=-|$)", folder.name)
                if feature and link in (folder, folder / f"{feature[0]}-FEATURE.md"):
                    dependencies.add(feature[0])
    return dependencies


# Check the Goals and Related sections of each feature spec against the map.
def check_reqs(docs: Path, spec: Spec, features: dict, report: Report) -> None:
    """A feature spec cannot be Approved before the spec. A feature spec with no goal is a failure when the feature spec is Approved."""
    active = {item for item, text in spec.items.items() if not inactive(text)}
    for path in feature_paths(docs, "*/*-FEATURE.md"):
        text = path.read_text(encoding="utf-8")
        status = re.search(r"^\*\*Status:\*\*\s*(\w+)", text, re.MULTILINE)
        strict = bool(status) and status.group(1) in ("Approved", "Done")
        if strict and not approved(spec):
            report.add(True, path, "the feature spec is Approved, but docs/project/PROJECT.md is not Approved")
        line = re.search(r"^\*\*Goals:\*\*\s*(.*)$", text, re.MULTILINE)
        goals = PROJECT_ID.findall(line.group(1)) if line else []
        if not goals:
            report.add(strict, path, "no **Goals:** line with a goal or constraint ID")
        fid = FEATURE_ID.search(path.name)
        for goal in goals:
            if goal not in active or goal.rsplit("-", 1)[1][0] not in "GC":
                report.add(True, path, f"**Goals:** names {goal}, which is not an active goal or constraint")
            elif fid and fid.group(0) in features and goal not in features[fid.group(0)][1]:
                report.add(False, path, f"{goal} is not in the Serves column of {fid.group(0)} in the feature map")
        if fid is None or fid[0] not in features:
            continue
        _, serves, depends = features[fid[0]]
        for goal in sorted(set(serves) - set(goals)):
            report.add(False, path, f"{goal} is in the Serves column for {fid[0]} but not in **Goals:**")
        related = related_dependencies(docs, path, text)
        if related is not None and related != set(depends):
            in_map = ", ".join(sorted(set(depends) - related)) or "none"
            in_related = ", ".join(sorted(related - set(depends))) or "none"
            report.add(False, path, f"feature dependencies differ: only in the map: {in_map}; "
                       f"only in Related: {in_related}")


def check_verification(docs: Path, spec: Spec, code: str | None, report: Report) -> None:
    """Check verification links and preserve the existing QA or SEC requirement for quality targets."""
    active = {item for item, text in spec.items.items() if not inactive(text)}
    goals = {item for item in active if spec.section_of[item] == "Goals"}
    targets = {item for item in active if spec.section_of[item] == "Quality targets"}
    assumptions: dict[str, str] = {}
    seen_assumptions: set[str] = set()
    for row in table_rows(spec, "Assumptions"):
        if "ID" not in row:
            continue  # Older assumption tables do not have IDs.
        label = row["ID"]
        item = label.removesuffix("[retired]").strip("` ")
        if not ASSUMPTION_ID.fullmatch(item) or (code and not item.startswith(code + "-")):
            report.add(False, spec.path, f"assumption needs an ID with the project code: {item or '(empty)'}")
            continue
        if item in seen_assumptions:
            report.add(True, spec.path, f"duplicate assumption ID {item}")
        seen_assumptions.add(item)
        if not (inactive(label) or inactive(row.get("Assumption", ""))):
            assumptions[item] = row.get("Verification", "")

    covered = covered_project_items(docs)
    valid = goals | targets | assumptions.keys()
    for item in sorted(covered.keys() - valid):
        kind = {"G": "goal", "N": "quality target", "A": "assumption"}[item.rsplit("-", 1)[1][0]]
        for path in covered[item]:
            report.add(True, path, f"**Covers:** names {item}, which is not an active {kind}")
    for target in sorted(targets - covered.keys()):
        report.add(False, spec.path, f"no QA or SEC case covers {target}")
    planned = {item: spec.fields[item]["Verification"] for item in goals if "Verification" in spec.fields[item]}
    planned.update(assumptions)
    for item, evidence in sorted(planned.items()):
        if item not in covered and evidence.strip().lower().rstrip(".") in ("", "none", "pending"):
            report.add(False, spec.path, f"{item} has no verification reference: name its case, task, plan, or evidence")


# Return the goals, quality targets, and assumptions named by QA or SEC cases.
def covered_project_items(docs: Path) -> dict[str, list[Path]]:
    covered: dict[str, list[Path]] = {}
    paths = feature_paths(docs, "*/*-QA.md") + feature_paths(docs, "*/*-SEC.md")
    for path in paths:
        lines = [line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("**Covers:**")]
        for item in {found for line in lines for found in VERIFICATION_ID.findall(line)}:
            covered.setdefault(item, []).append(path)
    return covered


# Report each intake file that is not in the Sources table: a warning for a Draft, a failure for an Approved spec.
def check_intake(docs: Path, spec: Spec, report: Report) -> None:
    intake = docs / "intake"
    if not intake.is_dir():
        return
    listed = " ".join(row.get("File", "") for row in table_rows(spec, "Sources"))
    for path in sorted(intake.rglob("*")):
        if path.is_file() and not path.name.startswith(".") and path.name not in listed:
            report.add(approved(spec), path, "new source, not read: read it, and add it to Sources in PROJECT.md")


# Check that each Accepted decision record is stated in a section, and that the section links back.
def check_decisions(docs: Path, report: Report) -> None:
    """A Replaced record must not be linked from a project document as the current decision."""
    folder = docs / "project" / "decisions"
    if not folder.is_dir():
        return
    project_texts = {path: path.read_text(encoding="utf-8") for path in (docs / "project").glob("*.md")}
    for record in sorted(folder.glob("*.md")):
        text = record.read_text(encoding="utf-8")
        status = re.search(r"^\*\*Status:\*\*\s*(\w+)", text, re.MULTILINE)
        status = status.group(1) if status else ""
        replaced_links = [path for path, other in project_texts.items() if record.name in other] if status == "Replaced" else []
        for path in replaced_links:
            report.add(True, path, f"links to {record.name}, which is Replaced: link to the new record")
        if status == "Accepted":
            check_stated_in(record, text, report)


# Check that an Accepted record links to the section that states its result, and that the file links back.
def check_stated_in(record: Path, text: str, report: Report) -> None:
    stated = STATED_IN.search(text)
    target = (record.parent / stated.group(1)).resolve() if stated else None
    if target is None or not target.is_file():
        report.add(True, record, "Accepted, but **Stated in:** does not link to a file that exists")
        return
    target_text = target.read_text(encoding="utf-8")
    if stated.group(2) and not re.search(rf"^#+\s+{re.escape(stated.group(2))}\s*$", target_text, re.MULTILINE):
        report.add(True, record, f"**Stated in:** names the section \"{stated.group(2)}\", which is not in {target.name}")
    if record.name not in target_text:
        report.add(True, target, f"does not link to {record.name}, which states its result here")


# Read the arguments, run the checks, and print the summary.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("docs", nargs="?", default="docs")
    docs = Path(parser.parse_args().docs)
    path = docs / "project" / "PROJECT.md"
    if not path.is_file():
        print(f"PROJECT SPEC: no file {path}", file=sys.stderr)
        return 2
    report = Report()
    spec = parse_spec(path, report)
    code, index = read_index(docs, report)
    check_header(spec, report)
    check_sections(spec, report)
    check_ids(spec, code, report)
    check_items(spec, report)
    check_tables(spec, report)
    check_approval(spec, report)
    check_readable(spec, report)
    features = read_map(spec, report)
    check_map(spec, features, report)
    check_milestones(spec, report)
    check_size(docs, spec, report)
    check_index(spec, features, index, report)
    check_reqs(docs, spec, features, report)
    check_verification(docs, spec, code, report)
    check_intake(docs, spec, report)
    check_decisions(docs, report)
    for failure in report.failures:
        print(f"FAIL {failure}", file=sys.stderr)
    for warning in report.warnings:
        print(f"WARN {warning}", file=sys.stderr)
    print(f"PROJECT SPEC: {len(spec.items)} items; {len(report.failures)} failures; {len(report.warnings)} warnings.")
    return 1 if report.failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
