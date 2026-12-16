"""Run the repository checks on this computer, one at a time, and show the time of each.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use it.
Run it only when the owner asks, and before a release. Issue #64 records the reason.

Commands:
    python3 -I maintenance/scripts/run_checks.py
        Run all the checks. Show one line for each check.
    python3 -I maintenance/scripts/run_checks.py --verbose
        Also show the full output of each check.

The checks are the same as the "checks" job in .github/workflows/checks.yml.
Gitleaks runs only when it is installed. Otherwise its line is NOT RUN.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TAIL_LINES = 20


def markdown_files() -> list[str]:
    # Get the Markdown files that Git tracks. Do not include dist/ and the CLAUDE.md template.
    out = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True, check=True)
    skip = ("dist/", "setup/templates/CLAUDE-template.md")
    return [f for f in out.stdout.splitlines() if not f.startswith(skip)]


def checks() -> list[tuple[str, list[str] | None]]:
    py = sys.executable
    items: list[tuple[str, list[str] | None]] = [
        ("Skill format", [py, "-I", "maintenance/scripts/check_skills.py"]),
        ("Chat versions in dist/", [py, "-I", "maintenance/scripts/bundle_skills.py", "--check"]),
        ("Writing", [py, "-I", "framework/skills/asd-ste100/scripts/check_writing.py", *markdown_files()]),
        ("Token review open items", [py, "-I", "maintenance/scripts/token_review.py", "open-items"]),
        ("Unit tests", [py, "-B", "-m", "unittest", "discover", "-s", "maintenance/tests"]),
    ]
    # Gitleaks is optional on this computer. GitHub runs it on each pull request.
    if shutil.which("gitleaks"):
        items.append(("Secret scan (Gitleaks)", ["gitleaks", "git", "--redact", "--no-banner", "--ignore-gitleaks-allow", "."]))
    else:
        items.append(("Secret scan (Gitleaks)", None))
    return items


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--verbose", action="store_true", help="show the full output of each check")
    args = parser.parse_args()

    failed = 0
    total = 0.0
    for name, cmd in checks():
        if cmd is None:
            print(f"NOT RUN         {name}: the tool is not installed")
            continue
        start = time.monotonic()
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        seconds = time.monotonic() - start
        total += seconds
        status = "PASS" if result.returncode == 0 else "FAIL"
        print(f"{status:<6} {seconds:7.1f}s  {name}", flush=True)
        output = (result.stdout + result.stderr).rstrip()
        if args.verbose and output:
            print(output)
        elif result.returncode != 0 and output:
            # Show only the end of the output of a failed check.
            print("\n".join(output.splitlines()[-TAIL_LINES:]))
        if result.returncode != 0:
            failed += 1
    print(f"Total {total:.1f}s, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
