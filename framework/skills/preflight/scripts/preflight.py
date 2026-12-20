#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Check that the tools and the workspace are ready before setup or work.

Usage:
    preflight.py [project] --skills <skills-folder> [--setup] [--branch NAME]
                 [--require-path PATH ...] [--json]

The script reads tools.json in each skill folder, and the project's own
.agents/tools.json when it exists. It runs each "check" command for this
operating system. It never installs a tool. The agent asks the owner first.

A tool with "platforms" runs only on those systems: macos, windows, linux.
"check" and "install" can be one string, or an object with one value for
each system.

--setup     Report all tools, installed or missing, with their install and docs
            fields, for the agent's security review. Skip the workspace checks.
(default)   Session mode: check the required and recommended tools, then the
            workspace: Git branch, uncommitted changes, required paths, and
            file names that break on other systems.

Exit codes: 0 = ready, 1 = a required tool or a workspace check failed,
2 = wrong arguments or no tools.json found.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
import os
from pathlib import Path
import re
import subprocess
import sys

CHECK_TIMEOUT = 30
SKIP_DIRS = {".git", "node_modules", "vendor", ".venv", "venv", "__pycache__", "build", "dist", ".build"}
WINDOWS_BAD_CHARS = re.compile(r'[<>:"|?*\\]')
WINDOWS_RESERVED = re.compile(r"^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(\..*)?$", re.IGNORECASE)

# The name of this operating system, as tools.json writes it.
SYSTEM = {"darwin": "macos", "win32": "windows"}.get(sys.platform, "linux")

# Stop check commands from installing or syncing packages as a side effect.
SAFE_ENV = {"npm_config_yes": "false", "UV_NO_SYNC": "1"}


# One line of the report: a tool or a workspace check, and its result.
@dataclass
class Result:
    """One check and its result."""

    kind: str
    name: str
    status: str
    detail: str
    skill: str = ""
    level: str = ""
    when: str = ""
    install: str = ""
    docs: str = ""


# Read every tools.json under the skills folder, then the project's own list.
def load_tools(skills: Path, project_tools: Path) -> list[tuple[str, dict]]:
    """Return (skill name, tool entry) pairs. Raise ValueError on a bad file."""
    found: list[tuple[str, dict]] = []
    paths = sorted(skills.glob("*/tools.json"))
    if project_tools.is_file():
        paths.append(project_tools)
    for path in paths:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError(f"{path}: {error}") from error
        for tool in data.get("tools", []):
            owner = "project" if path == project_tools else path.parent.name
            found.append((owner, tool))
    return found


# Pick the value for this system from a string, or from an object keyed by system.
def for_system(value: str | dict | None) -> str | None:
    """Return the value that applies to this operating system, or None."""
    if isinstance(value, dict):
        return value.get(SYSTEM)
    return value


# Run one check command, with a time limit and the safe environment.
def run_check(command: str, cwd: Path) -> tuple[str, str]:
    """Return (status, detail). READY when the command exits 0."""
    env = {**os.environ, **SAFE_ENV}
    try:
        result = subprocess.run(
            command, shell=True, cwd=cwd, env=env, capture_output=True,
            text=True, timeout=CHECK_TIMEOUT, stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired:
        return "NOT CHECKED", f"no answer in {CHECK_TIMEOUT} seconds"
    except OSError as error:
        return "NOT CHECKED", str(error)
    if result.returncode == 0:
        first = (result.stdout or result.stderr).strip().splitlines()
        return "READY", first[0][:80] if first else "exit 0"
    return "MISSING", f"exit {result.returncode}"


# Check each tool. Skip optional tools in session mode, and manual tools always.
def check_tools(tools: list[tuple[str, dict]], cwd: Path, setup: bool) -> list[Result]:
    """Return one Result for each tool, in skill order."""
    results: list[Result] = []
    seen: set[str] = set()
    for skill, tool in tools:
        name, level = tool.get("name", "?"), tool.get("level", "required")
        check, install = for_system(tool.get("check")), for_system(tool.get("install")) or ""

        # The same tool can appear in several skills. Check it once.
        if name in seen:
            continue
        seen.add(name)

        platforms = tool.get("platforms") or [SYSTEM]
        if SYSTEM not in platforms:
            status, detail = "OTHER SYSTEM", f"needed only on {', '.join(platforms)}"
        elif level == "manual":
            status, detail = "MANUAL", "A person checks this tool."
        elif not check:
            status, detail = "NOT CHECKED", f"no check command for {SYSTEM}"
        else:
            status, detail = run_check(check, cwd)
        results.append(Result(
            "tool", name, status, detail, skill, level, tool.get("when", ""),
            install if setup or status != "READY" else "",
            tool.get("docs", "") if setup or status != "READY" else "",
        ))
    return results


# Run a Git command in the project. Return None when Git is missing or fails.
def git(project: Path, *args: str) -> str | None:
    """Return the command output, or None."""
    try:
        result = subprocess.run(["git", *args], cwd=project, capture_output=True, text=True, check=False)
    except OSError:
        return None
    return result.stdout.strip() if result.returncode == 0 else None


# Check the Git workspace: a repository, the expected branch, and uncommitted changes.
def check_git(project: Path, branch: str | None) -> list[Result]:
    """Return the Git workspace results."""
    if git(project, "rev-parse", "--is-inside-work-tree") != "true":
        return [Result("workspace", "git", "NOT CHECKED", "not a Git repository, or Git is missing")]
    results: list[Result] = []
    current = git(project, "branch", "--show-current") or "(detached)"
    if branch and current != branch:
        results.append(Result("workspace", "branch", "FAIL", f"on {current}, expected {branch}"))
    else:
        results.append(Result("workspace", "branch", "READY", current))
    changes = (git(project, "status", "--porcelain") or "").splitlines()
    status = "WARN" if changes else "READY"
    results.append(Result("workspace", "uncommitted changes", status, f"{len(changes)} files"))
    return results


# Find file names that break on Windows, or on a file system that ignores case.
def check_names(project: Path) -> list[Result]:
    """Return one result for name collisions and one for names that Windows rejects."""
    seen: dict[str, str] = {}
    collisions: list[str] = []
    bad: list[str] = []
    for folder, dirs, files in os.walk(project):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in dirs + files:
            rel = os.path.relpath(os.path.join(folder, name), project)
            key = rel.casefold()
            if key in seen and seen[key] != rel:
                collisions.append(f"{seen[key]} / {rel}")
            seen.setdefault(key, rel)
            if WINDOWS_BAD_CHARS.search(name) or WINDOWS_RESERVED.match(name) or name.endswith((" ", ".")):
                bad.append(rel)
    return [
        Result("workspace", "names that differ only in case", "FAIL" if collisions else "READY",
               "; ".join(collisions[:5]) or "none"),
        Result("workspace", "names that Windows rejects", "WARN" if bad else "READY",
               "; ".join(bad[:5]) or "none"),
    ]


# Check that each required path exists in the project.
def check_paths(project: Path, paths: list[str]) -> list[Result]:
    """Return one result for each required path."""
    return [
        Result("workspace", f"path {p}", "READY" if (project / p).exists() else "FAIL",
               "found" if (project / p).exists() else "missing")
        for p in paths
    ]


def claude_project_rules(project: Path) -> tuple[bool, dict[str, list[str]]]:
    rules: dict[str, list[str]] = {"allow": [], "ask": [], "deny": []}
    found = False
    for name in ("settings.json", "settings.local.json"):
        path = project / ".claude" / name
        if not path.is_file():
            continue
        found = True
        try:
            permissions = json.loads(path.read_text(encoding="utf-8")).get("permissions", {})
            for key in rules:
                entries = permissions.get(key, [])
                if isinstance(entries, list):
                    rules[key].extend(rule for rule in entries if isinstance(rule, str) and rule.strip())
        except (OSError, ValueError, AttributeError):
            continue
    return found, rules


def check_claude_permissions(project: Path) -> list[Result]:
    """Check the project settings for a nonempty allow list."""
    found, rules = claude_project_rules(project)
    if rules["allow"] or (not found and not (project / ".claude" / "hooks" / "checks.json").is_file()):
        return []
    return [Result("workspace", "Claude Code permissions", "WARN",
                   "No allow rules found. Agents will stop at every prompt. "
                   "Run framework setup or ask the owner to add permissions.allow rules in Claude Code settings.")]


def generated_rule_matches(rule: str, probe: str) -> bool:
    """Match the rule forms that setup generates against one literal tool call."""
    if rule == probe or rule == probe.split("(", 1)[0]:
        return True
    if rule.startswith("Bash(") and rule.endswith(" *)"):
        return probe.startswith(rule[:-2]) or probe == rule[:-3] + ")"
    if rule.startswith("Edit(/") and rule.endswith("/**)"):
        return probe.startswith(rule[:-3])
    return False


def probe_claude_permissions(project: Path, probes: list[str]) -> list[Result]:
    """Report project rule coverage without running tools or starting Claude Code."""
    _, rules = claude_project_rules(project)
    results = []
    for probe in probes:
        # Claude Code uses Edit path rules for both Edit and Write.
        call = probe.replace("Write(", "Edit(", 1) if probe.startswith("Write(") else probe
        decision = next((key for key in ("deny", "ask", "allow")
                         if any(generated_rule_matches(rule, call) for rule in rules[key])), "")
        detail = {"deny": "Matching deny rule", "ask": "Matching ask rule", "allow": "Matching allow rule"}
        results.append(Result("workspace", probe, "READY" if decision == "allow" else "WARN",
                              detail.get(decision, "No matching setup-style rule. The call may prompt.")))
    return results


# Print the results as a table that a person can read.
def print_table(results: list[Result], setup: bool) -> None:
    """Print one line for each result, then the install details for each missing tool."""
    for r in results:
        label = f"{r.name} ({r.skill}, {r.level})" if r.kind == "tool" else r.name
        print(f"{r.status:<12} {label}: {r.detail}")
    todo = [r for r in results if r.kind == "tool" and r.status != "OTHER SYSTEM" and (setup or r.status == "MISSING")]
    if todo:
        print("\nFor the agent: check the security status of each tool below, then ask the owner.")
        for r in todo:
            when = f" When: {r.when}" if r.when else ""
            print(f"- {r.name} [{r.status}]: {r.docs} | install: {r.install}.{when}")


# Read the arguments, run the checks, and return the exit code.
def main() -> int:
    """Run the preflight checks."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("project", nargs="?", default=".", type=Path, help="the project root")
    parser.add_argument("--skills", type=Path, default=Path(".agents/skills"), help="the folder that holds the skill folders")
    parser.add_argument("--project-tools", type=Path, default=Path(".agents/tools.json"), help="the project's own tool list")
    parser.add_argument("--setup", action="store_true", help="setup mode: report all tools for the security review")
    parser.add_argument("--branch", help="the branch that the work must be on")
    parser.add_argument("--require-path", action="append", default=[], metavar="PATH")
    parser.add_argument("--permission-probe", action="append", default=[], metavar="TOOL_CALL",
                        help="preview project permission rules for a literal Bash, Edit, or Write call")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    project = args.project.resolve()
    if args.permission_probe:
        results = probe_claude_permissions(project, args.permission_probe)
        if args.json:
            print(json.dumps([asdict(row) for row in results], indent=4))
        else:
            print_table(results, False)
            print("Project rule preview only. Claude Code applies its runtime settings and hooks.")
        return 0
    skills = args.skills if args.skills.is_absolute() else project / args.skills
    try:
        extra = args.project_tools if args.project_tools.is_absolute() else project / args.project_tools
        tools = load_tools(skills, extra)
    except ValueError as error:
        print(f"Bad tools.json: {error}", file=sys.stderr)
        return 2
    if not tools:
        print(f"No tools.json found under {skills}", file=sys.stderr)
        return 2

    # Session mode checks only the tools that the work needs.
    if not args.setup:
        tools = [(s, t) for s, t in tools if t.get("level") in ("required", "recommended", None)]
    results = check_tools(tools, project, args.setup)
    if not args.setup:
        results += check_git(project, args.branch) + check_names(project) + check_paths(project, args.require_path)

    results += check_claude_permissions(project)

    if args.json:
        print(json.dumps([asdict(r) for r in results], indent=4))
    else:
        print_table(results, args.setup)
    failed = any(r.status == "FAIL" or (r.status == "MISSING" and r.level == "required") for r in results)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
