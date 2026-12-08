#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework
# Keep these lines in each copy of this file.

"""Check feature documents for names, status, IDs, traceability, and the index.

Usage: check_feature_docs.py <docs-folder>
The docs folder contains README.md (the index) and features/.

A missing QA or SEC case is a failure when the REQ is Approved or Done.
It is a warning while the REQ is Draft.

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
FILE = re.compile(rf"^({FEATURE_ID})-(REQ|QA|SEC|UX|TASKS)\.md$")
ITEM = re.compile(rf"^\*\*({FEATURE_ID})-([RQSUO])(\d{{2,}})\*\*(.*)$")
LINK_LINE = re.compile(r"^\*\*(Covers|Supports):\*\*\s*(.*)$")
REQ_ID = re.compile(rf"{FEATURE_ID}-R\d{{2,}}")
STATUS = re.compile(r"^\*\*Status:\*\*\s*(\w+)")
APPROVED_BY = re.compile(r"^\*\*Approved by:\*\*\s*(.*)$")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
PROJECT_CODE = re.compile(r"^\*\*Project code:\*\*\s*([A-Z][A-Z0-9]*)", re.MULTILINE)
STATUSES = ("Draft", "Approved", "Done", "Retired")
LETTER_FOR = {"REQ": "RO", "QA": "Q", "SEC": "S", "UX": "U", "TASKS": "T"}


@dataclass
class Doc:
    """One feature document and the items it defines."""

    path: Path
    kind: str
    status: str | None = None
    title: str | None = None
    purpose: str | None = None  # The first line after the title, when it is not a field or a heading.
    approved_by: str | None = None
    items: dict[str, str] = field(default_factory=dict)   # Item ID -> text after the ID.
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
        item = ITEM.match(line)
        if item:
            current = f"{item.group(1)}-{item.group(2)}{item.group(3)}"
            if current in doc.items:
                report.add(True, f"{path}:{number}", f"duplicate ID {current}")
            doc.items[current] = item.group(4)
        link = LINK_LINE.match(line)
        if link and current:
            doc.links[current] = REQ_ID.findall(link.group(2))
    return doc


# Check the header fields of one document.
def check_doc_header(feature: Feature, doc: Doc, report: Report) -> None:
    """Checks the title, the status, the approval line, and that each item belongs to this document."""
    expected = f"{feature.fid}-{doc.kind}:"
    if not (doc.title or "").startswith(expected):
        report.add(True, doc.path, f"title must start with \"{expected}\"")
    if doc.status not in STATUSES:
        report.add(True, doc.path, f"status must be one of {', '.join(STATUSES)}")
    if not doc.purpose:
        report.add(False, doc.path, "no purpose line: put one line after the title that says what the document is for")
    if doc.status in ("Approved", "Done") and not DATE.search(doc.approved_by or ""):
        report.add(True, doc.path, f"status is {doc.status} but **Approved by:** has no name and date")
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
            message = (f"file name must be {feature.fid}-REQ.md, -QA.md, -SEC.md, -UX.md, or -TASKS.md" if standard
                       else "not a standard feature document; link to it from the REQ so agents find it")
            report.add(standard, path, message)
            continue
        feature.docs[name.group(2)] = parse_doc(path, name.group(2), report)
        check_doc_header(feature, feature.docs[name.group(2)], report)
    return feature


# Check that each feature has its required documents.
def check_required_docs(feature: Feature, report: Report) -> None:
    """Checks that REQ exists, QA exists, SEC exists when needed, and statuses agree."""
    req = feature.docs.get("REQ")
    if req is None:
        report.add(True, feature.folder, "no REQ document")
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
        if doc.kind != "REQ" and req.status == "Draft" and doc.status in ("Approved", "Done"):
            report.add(True, doc.path, f"status is {doc.status} but the REQ is Draft")


# Check that each requirement has a test.
def check_traceability(features: list[Feature], report: Report) -> None:
    """Checks that each requirement is tested and that each case covers a real requirement."""
    requirements: dict[str, tuple[str, bool]] = {}  # ID -> (text, strict)
    for feature in features:
        req = feature.docs.get("REQ")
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
    if doc.kind == "REQ":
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
