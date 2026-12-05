#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework
# Keep these lines in each copy of this file.

"""Check the repository documents: presence, headings, local links, and the changelog.

Usage: check_repo_docs.py <repository-root> [--expect ...] [--since <git-ref> | --staged] [--strict]

README.md and LICENSE are always required. --expect names the other documents
that the project needs. A document that exists is checked even when it is not
expected.

Missing documents, empty documents, "TBD" sections, broken local links, and
changelog errors are failures. Missing headings are warnings, because an
existing project can keep its own headings.

--since compares the changed files with the base branch. It warns when code
changed but CHANGELOG.md did not, and when a manifest or a sample settings file
changed but README.md or INSTALL.md did not.
--staged does the same check on the staged files only. The pre-commit hook uses it.
--strict counts warnings as failures.

Exit codes: 0 = no failures, 1 = failures, 2 = wrong arguments or the root is not a folder.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

MAX_BYTES = 4 * 1024 * 1024
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")
TBD = re.compile(r"^\W*(TBD|TODO)\W*$", re.IGNORECASE)
VERSION_HEADING = re.compile(r"^##\s+\[?([^\]\s]+)\]?\s*(?:-\s*(\S+))?\s*$")


# Each document the checker knows: its key, default path, and expected headings.
@dataclass(frozen=True)
class DocType:
    """One kind of repository document."""

    key: str
    path: str
    headings: tuple[str, ...]


DOC_TYPES = (
    DocType("readme", "README.md", ("Overview", "Requirements", "Getting started", "Documentation", "License")),
    DocType("license", "LICENSE", ()),
    DocType("install", "INSTALL.md", ("Requirements", "Installation", "Configuration", "Verification", "Troubleshooting")),
    DocType("changelog", "CHANGELOG.md", ()),
    DocType("contributing", "CONTRIBUTING.md", ("Development setup", "Workflow", "Standards")),
    DocType("security", "SECURITY.md", ("Reporting", "Supported versions")),
    DocType("notices", "THIRD_PARTY_NOTICES.md", ("Notices", "How this list is made")),
    DocType("user-guide", "docs/user-guide/README.md", ("Getting started", "Tasks")),
    DocType("administration", "docs/administration/README.md", ("Configuration", "Operations", "Recovery")),
    DocType("api", "docs/api/README.md", ()),
)
ALWAYS = {"readme", "license"}
MANIFESTS = {
    "package.json", "composer.json", "pyproject.toml", "Gemfile", "go.mod",
    "Cargo.toml", "Package.swift", "Directory.Build.props",
}
NOT_USER_FACING = {"tests", "test", "__tests__", "spec", ".github", ".agents"}
SETTINGS_SAMPLES = {".env.example", ".env.sample", "config.example.json", "wp-config-sample.php"}


# Collects failures and warnings for the summary.
@dataclass
class Report:
    """Failures and warnings, in the order found."""

    failures: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def fail(self, path: str, message: str) -> None:
        self.failures.append(f"FAIL {path}: {message}")

    def warn(self, path: str, message: str) -> None:
        self.warnings.append(f"WARN {path}: {message}")


# Read a file as text, with a size limit, without running anything in it.
def read_text(path: Path) -> str:
    """Return the file text, or raise ValueError when it is too large or not UTF-8."""
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("file is larger than 4 MiB")
    return path.read_text(encoding="utf-8")


# Drop fenced code examples, so their headings and links are not checked.
def prose_lines(text: str) -> list[str]:
    """Return the lines outside fenced code blocks."""
    lines: list[str] = []
    fence = ""
    for raw in text.splitlines():
        line = raw.strip()
        marker = line[:3]
        if marker in ("```", "~~~"):
            fence = "" if fence == marker else (fence or marker)
            continue
        if not fence:
            lines.append(line)
    return lines


# Find local links whose target file or folder does not exist.
def check_links(root: Path, doc: Path, lines: list[str], report: Report) -> None:
    """Report broken relative links. Web links and anchors are not checked."""
    rel = doc.relative_to(root).as_posix()
    for line in lines:
        for match in LINK.finditer(line):
            target = urlsplit(match.group(1))
            if target.scheme or target.netloc or not target.path:
                continue
            resolved = (doc.parent / unquote(target.path)).resolve()
            if not resolved.is_relative_to(root):
                report.fail(rel, f"link leaves the repository: {target.path}")
            elif not resolved.exists():
                report.fail(rel, f"broken link: {target.path}")


# Check the changelog: an Unreleased section, and a valid date on each release.
def check_changelog(rel: str, lines: list[str], report: Report) -> None:
    """Report changelog structure errors."""
    versions = [m for line in lines if (m := VERSION_HEADING.match(line))]
    names = [m.group(1).casefold() for m in versions]
    if "unreleased" not in names:
        report.fail(rel, "no '## [Unreleased]' section")
    elif names.index("unreleased") != 0:
        report.fail(rel, "the Unreleased section is not the first section")
    for match in versions:
        name, when = match.group(1), match.group(2)
        if name.casefold() == "unreleased":
            continue
        try:
            date.fromisoformat(when or "")
        except ValueError:
            report.fail(rel, f"release {name} has no date in YYYY-MM-DD form")


# Check one document: not empty, no TBD sections, headings, links.
def check_doc(root: Path, doc_type: DocType, report: Report) -> None:
    """Run each check that applies to one document."""
    path = root / doc_type.path
    rel = doc_type.path
    try:
        text = read_text(path)
    except (OSError, ValueError) as error:
        report.fail(rel, f"cannot read: {error}")
        return
    if not text.strip():
        report.fail(rel, "the document is empty")
        return
    if not rel.endswith(".md"):
        return
    lines = prose_lines(text)

    # A section with only TBD is an empty document with a heading.
    for number, line in enumerate(lines, 1):
        if TBD.match(line):
            report.fail(rel, f"placeholder text '{line}' (prose line {number})")

    # Missing headings are warnings: an existing project keeps its own names.
    found = {m.group(1).strip("[]").casefold() for line in lines if (m := HEADING.match(line))}
    for heading in doc_type.headings:
        if heading.casefold() not in found:
            report.warn(rel, f"no '{heading}' heading")

    check_links(root, path, lines, report)
    if doc_type.key == "changelog":
        check_changelog(rel, lines, report)


# Ask Git for the changed files: since the base ref with untracked files, or only the staged files.
def changed_files(root: Path, ref: str | None) -> set[str]:
    """Return changed repository-relative paths. ref None means the staged files only."""
    if ref is None:
        commands = (["git", "diff", "--cached", "--name-only", "--"],)
    elif ref.startswith("-"):
        raise ValueError(f"not a Git ref: {ref}")
    else:
        commands = (
            ["git", "diff", "--name-only", ref, "--"],
            ["git", "ls-files", "--others", "--exclude-standard"],
        )
    paths: set[str] = set()
    for command in commands:
        result = subprocess.run(command, cwd=root, capture_output=True, text=True, check=False)
        if result.returncode != 0:
            raise ValueError(result.stderr.strip() or f"git exited {result.returncode}")
        paths.update(line for line in result.stdout.splitlines() if line)
    return paths


# A change users can see: not a document, a test, or a repository dotfile such as .gitignore.
def is_user_facing(path: str) -> bool:
    """Return True for files whose change belongs in the changelog."""
    name = path.rsplit("/", 1)[-1]
    top = path.split("/", 1)[0]
    if path.startswith("docs/") or name.endswith(".md") or name.startswith("LICENSE"):
        return False
    return top not in NOT_USER_FACING and not name.startswith(".")


# Compare the changed files with the documents that must change with them.
def check_sync(root: Path, ref: str | None, report: Report) -> None:
    """Warn when code, manifests, or sample settings changed without their documents."""
    label = f"since {ref}" if ref else "in the staged files"
    try:
        changed = changed_files(root, ref)
    except (OSError, ValueError) as error:
        report.fail("git", f"cannot list the changes {label}: {error}")
        return
    names = {path.rsplit("/", 1)[-1] for path in changed}

    # Code changed: the changelog should say what changed for the user.
    code = sorted(path for path in changed if is_user_facing(path))
    if code and (root / "CHANGELOG.md").is_file() and "CHANGELOG.md" not in changed:
        report.warn("CHANGELOG.md", f"{len(code)} code files changed {label}, but the changelog did not")

    # Manifest changed: requirements or the version can be out of date.
    for manifest in sorted(names & MANIFESTS):
        if "README.md" not in changed:
            report.warn("README.md", f"{manifest} changed; check the version and the requirements")

    # Sample settings changed: the configuration table can be out of date.
    install = "INSTALL.md" if (root / "INSTALL.md").is_file() else "README.md"
    for sample in sorted(names & SETTINGS_SAMPLES):
        if install not in changed:
            report.warn(install, f"{sample} changed; check the configuration section")


# Work out which documents to check, from the --expect list and the files present.
def select_docs(root: Path, expect: set[str], report: Report) -> list[DocType]:
    """Return the document types to check. Report each required one that is missing."""
    selected: list[DocType] = []
    for doc_type in DOC_TYPES:
        required = doc_type.key in ALWAYS or doc_type.key in expect
        if (root / doc_type.path).is_file():
            selected.append(doc_type)
        elif required:
            report.fail(doc_type.path, "required document is missing")
    return selected


# Read the arguments, run the checks, and print the summary.
def main() -> int:
    """Check the repository documents and return the exit code."""
    keys = [d.key for d in DOC_TYPES if d.key not in ALWAYS]
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", type=Path, help="the repository root folder")
    parser.add_argument("--expect", default="", help=f"comma-separated: {', '.join(keys)}")
    changes = parser.add_mutually_exclusive_group()
    changes.add_argument("--since", help="the base Git ref, such as main, to compare the changes with")
    changes.add_argument("--staged", action="store_true", help="compare the staged files only, for a pre-commit hook")
    parser.add_argument("--strict", action="store_true", help="count warnings as failures")
    args = parser.parse_args()

    root = args.root.resolve()
    if not root.is_dir():
        print(f"Not a folder: {args.root}", file=sys.stderr)
        return 2
    expect = {item.strip() for item in args.expect.split(",") if item.strip()}
    unknown = expect - set(keys)
    if unknown:
        parser.error(f"unknown --expect names: {', '.join(sorted(unknown))}")

    report = Report()
    docs = select_docs(root, expect, report)
    for doc_type in docs:
        check_doc(root, doc_type, report)
    if args.since or args.staged:
        check_sync(root, args.since, report)

    for line in report.failures + report.warnings:
        print(line)
    print(f"REPOSITORY DOCS: {len(docs)} documents; {len(report.failures)} failures; {len(report.warnings)} warnings.")
    print("Not checked: whether the commands work and the facts are true. Run the steps to check them.")
    if report.failures or (args.strict and report.warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
