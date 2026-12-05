#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework
# Keep these lines in each copy of this file.

"""Flag Python functions that need a structure review.

A flag is not a defect. It asks the author or reviewer to apply the code-design
skill: split out separable jobs, or document why the function stays whole.
A function is resolved when its docstring, or a comment directly above it or its
decorators, contains "structure-reviewed: <reason>".

Uses only the Python standard library. Run with Python 3.10 or later.
Exit codes: 0 = nothing unresolved, 1 = unresolved review items, 2 = error.
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

REVIEW_LINES = 60
REVIEW_BRANCHES = 15
REVIEW_NESTING = 3
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", "build", "dist", ".tox", ".mypy_cache", ".ruff_cache"}
REVIEWED = re.compile(r"structure-reviewed:\s*(\S.*?)\s*$", re.MULTILINE)

FUNCTION_TYPES = (ast.FunctionDef, ast.AsyncFunctionDef)
BRANCH_TYPES = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.IfExp, ast.match_case)
NESTING_TYPES = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.With, ast.AsyncWith, ast.Try, ast.Match)


# List the Python files in one folder.
def files_in_folder(folder: Path) -> list[Path]:
    """Return the .py files under one folder, without generated folders."""
    return [child for child in sorted(folder.rglob("*.py")) if not SKIP_DIRS.intersection(child.parts)]


# Turn the paths from the command line into a list of files.
def source_files(inputs: list[str]) -> list[Path]:
    """Return the .py files in the given files and folders."""
    found: list[Path] = []
    for item in inputs:
        path = Path(item)
        if path.is_file() and path.suffix == ".py":
            found.append(path)
        elif path.is_dir():
            found.extend(files_in_folder(path))
    return found


# Tell an elif apart from a nested if.
def is_elif(node: ast.AST, parent: ast.AST | None) -> bool:
    """Return True when an If node is the elif part of its parent If."""
    return isinstance(node, ast.If) and isinstance(parent, ast.If) and parent.orelse == [node]


# Measure a function: its branches and its deepest nesting.
def measure_body(function: ast.AST) -> tuple[int, int]:
    """Count branch points and the deepest control nesting, without entering child functions."""
    branches = 0
    deepest = 0

    # Walk the function body and count.
    def walk(node: ast.AST, parent: ast.AST | None, depth: int) -> None:
        nonlocal branches, deepest
        if isinstance(node, (*FUNCTION_TYPES, ast.Lambda, ast.ClassDef)):
            return
        if isinstance(node, BRANCH_TYPES):
            branches += 1
        if isinstance(node, ast.BoolOp):
            branches += len(node.values) - 1
        nested = isinstance(node, NESTING_TYPES) and not is_elif(node, parent)
        next_depth = depth + 1 if nested else depth
        deepest = max(deepest, next_depth)
        for child in ast.iter_child_nodes(node):
            walk(child, node, next_depth)

    for statement in function.body:
        walk(statement, function, 0)
    return branches, deepest


# Return the reasons a function needs review.
def review_reasons(function: ast.FunctionDef | ast.AsyncFunctionDef) -> list[str]:
    """Return the review reasons for one function, or an empty list."""
    length = (function.end_lineno or function.lineno) - function.lineno + 1
    branches, nesting = measure_body(function)
    reasons = []
    if length > REVIEW_LINES:
        reasons.append(f"{length} lines (over {REVIEW_LINES})")
    if branches > REVIEW_BRANCHES:
        reasons.append(f"{branches} branch points (over {REVIEW_BRANCHES})")
    if nesting > REVIEW_NESTING:
        reasons.append(f"nesting depth {nesting} (over {REVIEW_NESTING})")
    return reasons


# Find a structure-reviewed note for a function.
def reviewed_reason(function: ast.FunctionDef | ast.AsyncFunctionDef, lines: list[str]) -> str | None:
    """Return the structure-reviewed reason from the docstring or the comments above, or None."""
    docstring = ast.get_docstring(function) or ""
    match = REVIEWED.search(docstring)
    if match:
        return match.group(1)
    first = min([function.lineno, *[decorator.lineno for decorator in function.decorator_list]])
    index = first - 2
    while index >= 0 and lines[index].lstrip().startswith("#"):
        match = REVIEWED.search(lines[index])
        if match:
            return match.group(1)
        index -= 1
    return None


# Check each function in one file.
def check_file(path: Path, results: dict[str, list[str]]) -> None:
    """Check each function in one file and add the results to the lists."""
    try:
        text = path.read_text(encoding="utf-8")
        tree = ast.parse(text, filename=str(path))
    except (OSError, UnicodeDecodeError, SyntaxError) as error:
        results["errors"].append(f"ERROR {path}: cannot parse: {error}")
        return
    lines = text.splitlines()
    for node in ast.walk(tree):
        if not isinstance(node, FUNCTION_TYPES):
            continue
        reasons = review_reasons(node)
        if not reasons:
            continue
        where = f"{path}:{node.lineno}: function {node.name}: {', '.join(reasons)}"
        reason = reviewed_reason(node, lines)
        if reason is None:
            results["unresolved"].append(f"REVIEW {where}")
        else:
            results["resolved"].append(f"REVIEWED {where}: {reason}")


# Read the arguments, check each file, and print the summary.
def main(inputs: list[str]) -> int:
    """Scan the paths, print the review items, and return the exit code."""
    files = source_files(inputs or ["."])
    results: dict[str, list[str]] = {"unresolved": [], "resolved": [], "errors": []}
    if not files:
        results["errors"].append("ERROR No Python files found in the supplied paths.")
    for path in files:
        check_file(path, results)
    for message in results["errors"] + results["unresolved"] + results["resolved"]:
        print(message, file=sys.stderr)
    print(
        f"PY STRUCTURE: {len(files)} files; {len(results['unresolved'])} need review; "
        f"{len(results['resolved'])} reviewed; {len(results['errors'])} errors."
    )
    if results["unresolved"]:
        print('For each REVIEW: split out separable jobs (see the code-design skill), or add')
        print('"structure-reviewed: <reason>" to the docstring or a comment directly above the function.')
    if results["errors"]:
        return 2
    return 1 if results["unresolved"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
