#!/usr/bin/env python3
"""Run language-aware source complexity checks without installing packages."""

from __future__ import annotations

import argparse
import ast
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IGNORED = {
    ".git", ".venv", "venv", "vendor", "node_modules", "dist", "build",
    "__pycache__", ".next", "coverage", ".tox", ".mypy_cache", ".pytest_cache",
}
PARSABLE = {".py", ".php", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".mts", ".cts"}
REVIEW_ONLY = {
    ".html", ".htm", ".css", ".scss", ".sql", ".vue", ".svelte",
    ".java", ".cs", ".go", ".rs", ".rb", ".sh", ".bash", ".zsh",
    ".command", ".ps1", ".psm1", ".psd1", ".swift", ".xaml",
    ".storyboard", ".xib", ".entitlements", ".plist", ".pbxproj",
    ".csproj", ".props", ".targets",
    ".kt", ".dart", ".ex", ".exs",
}
WARN_LINES = 60
BLOCK_LINES = 120
WARN_BRANCHES = 15
WARN_FILE_LINES = 600
BLOCK_FILE_LINES = 2000


def find_sources(paths: list[str]) -> list[Path]:
    """Collect relevant first-party files and skip generated dependency trees."""
    found: set[Path] = set()
    for raw in paths:
        location = Path(raw)
        if not location.exists():
            raise FileNotFoundError(f"Source path does not exist: {raw}")
        if location.is_file() and location.suffix.lower() not in PARSABLE | REVIEW_ONLY:
            raise ValueError(f"Unsupported explicit source file: {raw}")
        candidates = location.rglob("*") if location.is_dir() else [location]
        for entry in candidates:
            if not entry.is_file() or entry.suffix.lower() not in PARSABLE | REVIEW_ONLY:
                continue
            if any(part in IGNORED for part in entry.parts):
                continue
            if entry.name.endswith((".min.js", ".min.css", ".generated.ts", ".g.ts")):
                continue
            found.add(entry)
    return sorted(found)


def count_branches(function: ast.FunctionDef | ast.AsyncFunctionDef) -> int:
    """Count decisions without including independent nested functions."""
    branches = 0
    stack: list[ast.AST] = [*function.body]
    while stack:
        node = stack.pop()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
            continue
        if isinstance(node, (ast.If, ast.IfExp, ast.For, ast.AsyncFor, ast.While,
                             ast.ExceptHandler, ast.Match, ast.comprehension)):
            branches += 1
        stack.extend(ast.iter_child_nodes(node))
    return branches


def inspect_python(file: Path) -> tuple[list[str], list[str], int]:
    """Use Python syntax trees to measure real function body spans."""
    failures: list[str] = []
    warnings: list[str] = []
    try:
        parsed = ast.parse(file.read_text(encoding="utf-8"), filename=str(file))
    except (SyntaxError, UnicodeError, OSError) as error:
        return [f"{file}: cannot parse Python: {error}"], [], 0
    functions = [node for node in ast.walk(parsed)
                 if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))]
    for node in functions:
        lines = (node.end_lineno or node.lineno) - node.lineno + 1
        name = f"{file}:{node.lineno}: function {node.name} ({lines} lines)"
        if lines > BLOCK_LINES:
            failures.append(f"{name}: BLOCK: exceeds {BLOCK_LINES} lines")
        elif lines > WARN_LINES:
            warnings.append(f"{name}: REVIEW: exceeds {WARN_LINES} lines")
        branches = count_branches(node)
        if branches > WARN_BRANCHES:
            warnings.append(f"{name}: REVIEW: {branches} branch points")
    return failures, warnings, len(functions)


def run_external(command: list[str]) -> tuple[int, str, str]:
    """Run an approved existing analyzer without shell expansion or installation."""
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=False, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as error:
        return 2, "", f"NOT VERIFIED: Cannot run analyzer: {error}"
    return result.returncode, result.stdout.strip(), result.stderr.strip()


def main() -> int:
    """Check supported languages and report every unverified scope."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", help="Source file or directory to check")
    args = parser.parse_args()
    try:
        sources = find_sources(args.paths)
    except FileNotFoundError as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    except ValueError as error:
        print(f"NOT VERIFIED: {error}", file=sys.stderr)
        return 2
    if not sources:
        print("NOT VERIFIED: No supported source files were found.", file=sys.stderr)
        return 2

    failed = False
    unchecked = False
    for file in sources:
        try:
            lines = len(file.read_text(encoding="utf-8").splitlines())
        except (OSError, UnicodeError) as error:
            print(f"FAIL: {file}: cannot read source: {error}", file=sys.stderr)
            failed = True
            continue
        if lines > BLOCK_FILE_LINES:
            print(f"BLOCK: {file}: {lines} lines exceed {BLOCK_FILE_LINES} lines", file=sys.stderr)
            failed = True
        elif lines > WARN_FILE_LINES:
            print(f"REVIEW: {file}: {lines} lines exceed {WARN_FILE_LINES} lines", file=sys.stderr)
    for file in [item for item in sources if item.suffix.lower() == ".py"]:
        failures, warnings, count = inspect_python(file)
        for message in failures + warnings:
            print(message, file=sys.stderr)
        print(f"PYTHON STRUCTURE: {file}: {count} functions, {len(failures)} failures, {len(warnings)} warnings.")
        failed |= bool(failures)

    groups = [
        ("PHP", [item for item in sources if item.suffix.lower() == ".php"], "php", "check_php_structure.php"),
        ("JS/TS", [item for item in sources if item.suffix.lower() in
                   {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".mts", ".cts"}],
         "node", "check_typescript_structure.cjs"),
    ]
    for label, files, executable, script in groups:
        if not files:
            continue
        if not shutil.which(executable):
            print(f"NOT VERIFIED: {label} analyzer requires existing approved {executable}.", file=sys.stderr)
            unchecked = True
            continue
        helper = ROOT / script
        if not helper.is_file():
            print(f"NOT VERIFIED: Missing {label} analyzer helper: {helper}", file=sys.stderr)
            unchecked = True
            continue
        returncode, stdout, stderr = run_external([executable, str(helper), *map(str, files)])
        if stdout:
            print(stdout)
        if stderr:
            print(stderr, file=sys.stderr)
        if returncode == 1:
            failed = True
        elif returncode != 0:
            unchecked = True

    for file in [item for item in sources if item.suffix.lower() in REVIEW_ONLY]:
        print(f"MANUAL REVIEW REQUIRED: {file}: use the approved language or component-specific checks.")
        unchecked = True
    if failed:
        print("CODE STRUCTURE: FAIL. Required correction or approved exception.")
        return 1
    if unchecked:
        print("CODE STRUCTURE: NOT VERIFIED. Required coverage or manual review is incomplete.")
        return 2
    print("CODE STRUCTURE: Measured checks passed. Independent review is still required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
