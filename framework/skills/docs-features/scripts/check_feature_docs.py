#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Check feature documents for names, status, IDs, traceability, and the index.

Usage: check_feature_docs.py <docs-folder>
The docs folder contains README.md (the index) and features/.

A missing QA or SEC case is a failure when the feature spec is Approved or Done.
It is a warning while the feature spec is Draft.

In a feature spec, it also checks the sections, the clarity check line, the five requirement forms,
the slices, the sensitivity values in Data, and the links in Related. It warns about
a requirement with a number and no **Why:** line, the size signals, a new or changed
entity with no DESIGN document, and a UX document without each screen state.

Exit codes: 0 = no failures, 1 = failures, 2 = no features folder.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path
import re
import sys

FEATURE_ID = r"[A-Z][A-Z0-9]*-\d{3}"
FOLDER = re.compile(rf"^({FEATURE_ID})-[a-z0-9]+(?:-[a-z0-9]+)*$")
FILE = re.compile(rf"^({FEATURE_ID})-(FEATURE|QA|SEC|UX|TASKS|DESIGN|DEFECTS)\.md$")
ITEM = re.compile(rf"^\*\*({FEATURE_ID})-([RQSUOD])(\d{{2,}})\*\*(.*)$")
LINK_LINE = re.compile(r"^\*\*(Covers|Supports):\*\*\s*(.*)$")
REQUIREMENT_ID = re.compile(rf"{FEATURE_ID}-R\d{{2,}}")
STATUS = re.compile(r"^\*\*Status:\*\*\s*(\w+)")
APPROVED_BY = re.compile(r"^\*\*Approved by:\*\*\s*(.*)$")
CLARITY = re.compile(r"^\*\*Clarity check:\*\*\s*(.*)$")
WHY = re.compile(r"^\*\*Why:\*\*\s*\S")
HEADING = re.compile(r"^## (.+?)\s*$")
TAGS = re.compile(r"^\s*(?:\[[a-z]+\]\s*)*")
LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")  # A link with a title, such as (path "title"), is read too.
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
CLARITY_DONE = re.compile(r"^\S.*,\s*\d{4}-\d{2}-\d{2}\.?$")  # "<reader>, <date>." as clarity.md says.
UX_SCREEN = re.compile(rf"^\*\*({FEATURE_ID}-U\d{{2,}})\*\*")
PROJECT_CODE = re.compile(r"^\*\*Project code:\*\*\s*([A-Z][A-Z0-9]*)", re.MULTILINE)
STATUSES = ("Draft", "Approved", "Done", "Retired")
LETTER_FOR = {"FEATURE": "RO", "QA": "Q", "SEC": "S", "UX": "U", "TASKS": "T", "DESIGN": "", "DEFECTS": "D"}
SPEC_SECTIONS = ("Goal", "Digest and open items", "Scope", "Actors", "Data", "Requirements", "Slices", "Changes", "Related")
FORMS = ("The ", "When ", "While ", "If ", "Where ")
SENSITIVITY = ("Public", "Internal", "Personal", "Secret")
UX_STATES = ("First use", "Empty", "Loading", "Partial", "Normal", "Error", "No permission")
LIMITS = {"active requirements": 20, "slices": 4, "open items": 5}  # Warn above these numbers.


@dataclass
class Doc:
    """One feature document and the items it defines."""

    path: Path
    kind: str
    status: str | None = None
    title: str | None = None
    purpose: str | None = None  # The first line after the title, when it is not a field or a heading.
    approved_by: str | None = None
    clarity: str | None = None  # The text of the **Clarity check:** line.
    items: dict[str, str] = field(default_factory=dict)   # Item ID -> text after the ID.
    why: set[str] = field(default_factory=set)  # Item IDs with a **Why:** line.
    sections: dict[str, list[str]] = field(default_factory=dict)  # "## " heading -> the lines below it.
    links: dict[str, list[str]] = field(default_factory=dict)  # Case ID -> requirement IDs.


@dataclass
class Feature:
    """One feature folder and its documents."""

    folder: Path
    fid: str
    docs: dict[str, Doc] = field(default_factory=dict)


# Collects failures and warnings for the summary.
class Report:
    """Collects failures and warnings."""

    # Start with empty lists.
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.warnings: list[str] = []

    # Record one failure or warning.
    def add(self, failed: bool, where: object, message: str) -> None:
        """Records one finding as a failure or a warning."""
        (self.failures if failed else self.warnings).append(f"{where}: {message}")


# Read one feature document and its item IDs.
def parse_doc(path: Path, kind: str, report: Report) -> Doc:
    """Reads one document: title, status, item definitions, and Covers or Supports lines."""
    doc = Doc(path, kind)
    current: str | None = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if doc.title is None and line.startswith("# "):
            doc.title = line[2:].strip()
            continue
        if doc.title is not None and doc.purpose is None and line.strip():
            doc.purpose = "" if line.startswith(("**", "#")) else line.strip()
        status = STATUS.match(line)
        if status and doc.status is None:
            doc.status = status.group(1)
        approved_by = APPROVED_BY.match(line)
        if approved_by and doc.approved_by is None:
            doc.approved_by = approved_by.group(1).strip()
        clarity = CLARITY.match(line)
        if clarity and doc.clarity is None:
            doc.clarity = clarity.group(1).strip()
        heading = HEADING.match(line)
        if heading:
            section = heading.group(1)
            doc.sections.setdefault(section, [])
        elif doc.sections:
            doc.sections[section].append(line)
        if WHY.match(line) and current:
            doc.why.add(current)
        item = ITEM.match(line)
        if item:
            current = f"{item.group(1)}-{item.group(2)}{item.group(3)}"
            if current in doc.items:
                report.add(True, f"{path}:{number}", f"duplicate ID {current}")
            doc.items[current] = item.group(4)
        link = LINK_LINE.match(line)
        if link and current:
            doc.links[current] = REQUIREMENT_ID.findall(link.group(2))
    return doc


# Check the header fields of one document.
def check_doc_header(feature: Feature, doc: Doc, report: Report) -> None:
    """Checks the title, the status, the approval line, and that each item belongs to this document."""
    expected = f"{feature.fid}-{doc.kind}:"
    if not (doc.title or "").startswith(expected):
        report.add(True, doc.path, f"title must start with \"{expected}\"")

    # A DEFECTS file has no status or approval. Each entry has a **State:** line. Its item IDs are still checked.
    if doc.kind != "DEFECTS":
        if doc.status not in STATUSES:
            report.add(True, doc.path, f"status must be one of {', '.join(STATUSES)}")
        if not doc.purpose:
            report.add(False, doc.path, "no purpose line: put one line after the title that says what the document is for")
        if doc.status in ("Approved", "Done") and not DATE.search(doc.approved_by or ""):
            report.add(True, doc.path, f"status is {doc.status} but **Approved by:** has no name and date")

    # Each item belongs to this feature and uses the letter of this document.
    for item_id in doc.items:
        letter = item_id.split("-")[2][0]
        if not item_id.startswith(feature.fid + "-"):
            report.add(True, doc.path, f"{item_id} does not belong to feature {feature.fid}")
        elif letter not in LETTER_FOR[doc.kind]:
            report.add(True, doc.path, f"{item_id} uses letter {letter}; {doc.kind} uses {LETTER_FOR[doc.kind]}")


# Load all documents of one feature folder.
def load_feature(folder: Path, report: Report) -> Feature | None:
    """Checks one feature folder's names and reads its documents."""
    match = FOLDER.match(folder.name)
    if not match:
        report.add(True, folder, "folder name must be <PROJECT>-<NNN>-<description>, lowercase description")
        return None
    feature = Feature(folder, match.group(1))
    for path in sorted(folder.glob("*.md")):
        name = FILE.match(path.name)
        if not name or name.group(1) != feature.fid:
            standard = path.name.startswith(feature.fid + "-")
            message = (f"file name must be {feature.fid}-FEATURE.md, -QA.md, -SEC.md, -UX.md, -DESIGN.md, -TASKS.md, or -DEFECTS.md" if standard
                       else "not a standard feature document; link to it from the feature spec so agents find it")
            report.add(standard, path, message)
            continue
        feature.docs[name.group(2)] = parse_doc(path, name.group(2), report)
        check_doc_header(feature, feature.docs[name.group(2)], report)
    return feature


# Check that each feature has its required documents.
def check_required_docs(feature: Feature, report: Report) -> None:
    """Checks that feature spec exists, QA exists, SEC exists when needed, and statuses agree."""
    req = feature.docs.get("FEATURE")
    if req is None:
        report.add(True, feature.folder, "no feature spec document")
        return
    strict = req.status in ("Approved", "Done")
    needs_sec = any("[security]" in text for item_id, text in req.items.items() if "-R" in item_id)
    if "QA" not in feature.docs:
        report.add(strict, feature.folder, "no QA document")
    if needs_sec and "SEC" not in feature.docs:
        report.add(strict, feature.folder, "no SEC document, but a requirement is [security]")
    open_items = [i for i, text in req.items.items() if "-O" in i and "[retired]" not in text and "[closed]" not in text]
    if open_items and req.status != "Draft":
        report.add(True, req.path, f"status is {req.status} but open items remain: {', '.join(open_items)}")
    for doc in feature.docs.values():
        if doc.kind != "FEATURE" and req.status == "Draft" and doc.status in ("Approved", "Done"):
            report.add(True, doc.path, f"status is {doc.status} but the feature spec is Draft")


# Return the active requirements of a feature spec: ID -> text without the leading tags.
def active_requirements(req: Doc) -> dict[str, str]:
    """Returns each requirement that is not retired, with its tags removed."""
    return {item_id: TAGS.sub("", text).strip() for item_id, text in req.items.items()
            if "-R" in item_id and "[retired]" not in text}


# Return the rows of the table in a section that has the given column. Each row is a dict.
def table_with(lines: list[str], column: str) -> list[dict[str, str]]:
    """Reads each Markdown table in the lines. Returns the rows of the tables that have the column."""
    rows: list[dict[str, str]] = []
    header: list[str] | None = None
    for line in lines:
        if not line.strip().startswith("|"):
            header = None
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if header is None:
            header = cells
        elif not all(set(cell) <= set("-: ") for cell in cells) and column in header:
            rows.append(dict(zip(header, cells)))
    return rows


# Check the sections, the forms, the slices, the data, and the links of one feature spec.
def check_req_structure(feature: Feature, report: Report) -> None:
    """Checks the feature spec rules in the docs-features skill's references/feature-spec.md that a script can check."""
    req = feature.docs.get("FEATURE")
    if req is None:
        return
    strict = req.status in ("Approved", "Done")
    for section in SPEC_SECTIONS:
        if section not in req.sections:
            report.add(strict, req.path, f"no \"## {section}\" section")
    if "Dependencies" in req.sections:
        report.add(False, req.path, "\"## Dependencies\" is replaced by \"## Related\", with a Type column")
    if req.clarity is None:
        report.add(strict, req.path, "no **Clarity check:** line")
    elif strict and not CLARITY_DONE.match(req.clarity):
        report.add(True, req.path, f"status is {req.status} but **Clarity check:** is not \"<reader>, <date>.\"")
    requirements = active_requirements(req)

    # Count the numbered slices that name each requirement. Each requirement is in one slice.
    slice_count: dict[str, int] = {}
    for line in req.sections.get("Slices", []):
        if re.match(r"^\d+\. ", line):
            for rid in set(REQUIREMENT_ID.findall(line)):
                slice_count[rid] = slice_count.get(rid, 0) + 1
    for item_id, text in requirements.items():
        if not text.startswith(FORMS):
            report.add(strict, req.path, f"{item_id} does not start with one of the five forms: The, When, While, If, Where")
        elif text.startswith("If ") and ", then " not in text:
            report.add(strict, req.path, f"{item_id} starts with \"If\" but has no \", then\"")
        if re.search(r"\d", text) and item_id not in req.why and "[src:" not in text:
            report.add(False, req.path, f"{item_id} has a number but no **Why:** line")
        if "Slices" in req.sections and slice_count.get(item_id, 0) == 0:
            report.add(strict, req.path, f"{item_id} is in no slice")
        elif slice_count.get(item_id, 0) > 1:
            report.add(strict, req.path, f"{item_id} is in {slice_count[item_id]} slices: put it in one slice")
    check_req_data(feature, req, strict, report)
    check_req_related(req, strict, report)
    open_items = [i for i, text in req.items.items() if "-O" in i and "[retired]" not in text and "[closed]" not in text]
    counts = {"active requirements": len(requirements), "open items": len(open_items),
              "slices": sum(1 for line in req.sections.get("Slices", []) if re.match(r"^\d+\. ", line))}
    for name, limit in LIMITS.items():
        if counts[name] > limit:
            report.add(False, req.path, f"{counts[name]} {name}, more than {limit}: split the feature, or write the reason in **Changes**")


# Check the sensitivity values and the design trigger in the Data section.
def check_req_data(feature: Feature, req: Doc, strict: bool, report: Report) -> None:
    """Sensitivity is a closed list. A new or changed entity needs a DESIGN document."""
    data = req.sections.get("Data", [])
    for row in table_with(data, "Sensitivity"):
        if row.get("Sensitivity") not in SENSITIVITY:
            report.add(strict, req.path, f"field {row.get('Field', '')[:30]}: sensitivity must be one of {', '.join(SENSITIVITY)}")
    if any(re.search(r"\((new|changed)", line) for line in data) and "DESIGN" not in feature.docs:
        report.add(False, req.path, "Data has a new or changed entity, but the feature has no DESIGN document. See references/design.md")


# Check that each link in the Related section points to a file that exists.
def check_req_related(req: Doc, strict: bool, report: Report) -> None:
    """Related links are relative paths. Web links are not checked. A broken link is a warning while the feature spec is Draft."""
    for line in req.sections.get("Related", []):
        for target in LINK.findall(line):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            if not (req.path.parent / target.split("#")[0]).exists():
                report.add(strict, req.path, f"Related link {target} does not exist")


# Check the UX states and the DESIGN alternatives.
def check_other_docs(feature: Feature, report: Report) -> None:
    """A UX document lists each screen state. A DESIGN document lists at least one alternative."""
    ux = feature.docs.get("UX")
    if ux is not None:

        # Collect the state rows of each screen. A screen starts at its U item line.
        states: dict[str, set[str]] = {}
        screen: str | None = None
        for line in ux.path.read_text(encoding="utf-8").splitlines():
            start = UX_SCREEN.match(line)
            if start:
                screen = start.group(1)
                states[screen] = set()
            elif screen:
                for state in UX_STATES:
                    if re.match(rf"^\|\s*{re.escape(state)}\s*\|", line):
                        states[screen].add(state)

        # Each screen has a row for each state.
        for screen, found in states.items():
            for state in UX_STATES:
                if state not in found:
                    report.add(ux.status in ("Approved", "Done"), ux.path, f"{screen}: no \"{state}\" row in its states table")
    design = feature.docs.get("DESIGN")
    if design is not None and not table_with(design.sections.get("Alternatives considered", []), "Alternative"):
        report.add(design.status in ("Approved", "Done"), design.path, "no row under \"## Alternatives considered\"")


# Check that each requirement has a test.
def check_traceability(features: list[Feature], report: Report) -> None:
    """Checks that each requirement is tested and that each case covers a real requirement."""
    requirements: dict[str, tuple[str, bool]] = {}  # ID -> (text, strict)
    for feature in features:
        req = feature.docs.get("FEATURE")
        for item_id, text in (req.items.items() if req else []):
            if "-R" in item_id:
                requirements[item_id] = (text, req.status in ("Approved", "Done"))
    covered: dict[str, set[str]] = {"QA": set(), "SEC": set()}
    for feature in features:
        for doc in feature.docs.values():
            check_links(doc, requirements, covered, report)
    for item_id, (text, strict) in requirements.items():
        if "[retired]" in text:
            continue
        if item_id not in covered["QA"]:
            report.add(strict, item_id, "no QA case covers this requirement")
        if "[security]" in text and item_id not in covered["SEC"]:
            report.add(strict, item_id, "[security] requirement has no SEC case")


# Check that each test points to a real requirement.
def check_links(doc: Doc, requirements: dict, covered: dict, report: Report) -> None:
    """Checks one document's Covers or Supports lines and records what they cover."""
    if doc.kind in ("FEATURE", "DESIGN", "DEFECTS"):
        return
    for item_id in doc.items:
        targets = doc.links.get(item_id)
        if targets is None:
            label = "Supports" if doc.kind == "UX" else "Covers"
            report.add(doc.kind != "UX", doc.path, f"{item_id} has no **{label}:** line")
            continue
        for target in targets:
            if target not in requirements:
                report.add(True, doc.path, f"{item_id} points to {target}, which does not exist")
            elif "[retired]" in requirements[target][0]:
                report.add(False, doc.path, f"{item_id} points to retired {target}")
            elif doc.kind in covered:
                covered[doc.kind].add(target)


# Check that the docs index lists each feature.
def check_index(docs_dir: Path, features: list[Feature], report: Report) -> None:
    """Checks the index: project code, one entry per feature, and unique feature numbers."""
    index = docs_dir / "README.md"
    if not index.is_file():
        report.add(True, index, "no index file")
        return
    text = index.read_text(encoding="utf-8")
    code = PROJECT_CODE.search(text)
    if code is None:
        report.add(True, index, "no **Project code:** line")
    seen: dict[str, Path] = {}
    for feature in features:
        if feature.folder.name not in text:
            report.add(True, index, f"does not list {feature.folder.name}")
        if code and not feature.fid.startswith(code.group(1) + "-"):
            report.add(True, feature.folder, f"project code is not {code.group(1)}")
        if feature.fid in seen:
            report.add(True, feature.folder, f"feature ID {feature.fid} is also used by {seen[feature.fid].name}")
        seen.setdefault(feature.fid, feature.folder)


# Read the arguments, run the checks, and print the summary.
def main() -> int:
    """Checks the feature documents and prints the findings."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("docs", nargs="?", default="docs")
    docs_dir = Path(parser.parse_args().docs)
    features_dir = docs_dir / "features"
    if not features_dir.is_dir():
        print(f"FEATURE DOCS: no folder {features_dir}", file=sys.stderr)
        return 2
    report = Report()
    folders = sorted(p for p in features_dir.iterdir() if p.is_dir())
    features = [f for f in (load_feature(folder, report) for folder in folders) if f]
    for feature in features:
        check_required_docs(feature, report)
        check_req_structure(feature, report)
        check_other_docs(feature, report)
    check_traceability(features, report)
    check_index(docs_dir, features, report)
    for failure in report.failures:
        print(f"FAIL {failure}", file=sys.stderr)
    for warning in report.warnings:
        print(f"WARN {warning}", file=sys.stderr)
    print(f"FEATURE DOCS: {len(features)} features; {len(report.failures)} failures; {len(report.warnings)} warnings.")
    return 1 if report.failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
