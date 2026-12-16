#!/usr/bin/env python3
"""Check the format of each skill in framework/skills/.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this script.

This script finds the format errors that stop a skill from loading or working:
a wrong name, a missing description, a broken link, or a bad tools.json file.
Run this script after each change to a skill, when the owner asks, and before a release.
The tests for this script are in maintenance/tests/repo/test_check_skills.py.

Usage: check_skills.py [skills-folder] [--tests tests-folder]
    skills-folder: default framework/skills
    tests-folder:  default maintenance/tests/framework

For each skill folder, this script checks that:
- SKILL.md exists, with front matter: a name that matches the folder, a description, the MIT license,
  and metadata with the author, copyright, source, and notice.
- Each relative link in each Markdown file points to a file or folder that exists.
  Templates in assets/ are skipped, because the links in a template point into the target project.
- tools.json, when present, parses and has the required fields. Each "check" is a
  command, not a sentence. A manual tool has no check command.
- Each file in scripts/ has a test file in the framework tests folder. A test file covers a script
  when the test file contains the script's path, such as "docs-tasks/scripts/check_tasks.py".
  The scripts in the agents/ and hooks/ folders next to the skills folder are checked the same way.
- Each file in scripts/, and each script in hooks/, is named in a file that tells a project to run it:
  a Markdown or JSON file in the skills, agents, or hooks folder, or a setup template. A script that
  nothing names is copied into projects, but no agent or hook runs it.

Exit codes: 0 = no failures, 1 = failures, 2 = the skills folder does not exist.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONT = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n", re.S)
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
LEVELS = {"required", "recommended", "manual"}
SYSTEMS = {"macos", "windows", "linux"}
TOOL_FIELDS = ("name", "purpose", "level", "docs")
METADATA_KEYS = ("author", "copyright", "source", "notice")
MAX_NAME = 64
MAX_DESCRIPTION = 1024


# Read the front matter of SKILL.md and check the name and the description.
def check_front_matter(folder: Path, failures: list[str]) -> None:
    """Add a failure for each front matter problem."""
    path = folder / "SKILL.md"
    if not path.is_file():
        failures.append(f"{folder.name}: no SKILL.md")
        return
    text = path.read_text(encoding="utf-8")
    match = FRONT.match(text)
    if not match:
        failures.append(f"{folder.name}/SKILL.md: no front matter")
        return
    fields = dict(re.findall(r"^(\w+):\s*(.*)$", match.group(1), re.M))
    name, description = fields.get("name", ""), fields.get("description", "")
    if name != folder.name:
        failures.append(f"{folder.name}/SKILL.md: name '{name}' does not match the folder")
    if not NAME.match(name) or len(name) > MAX_NAME:
        failures.append(f"{folder.name}/SKILL.md: name must be lowercase words with hyphens, {MAX_NAME} characters or fewer")
    if not description.strip():
        failures.append(f"{folder.name}/SKILL.md: no description")
    elif len(description) > MAX_DESCRIPTION:
        failures.append(f"{folder.name}/SKILL.md: description is {len(description)} characters (limit {MAX_DESCRIPTION})")
    if not text[match.end():].strip():
        failures.append(f"{folder.name}/SKILL.md: no instructions after the front matter")

    # A copied skill keeps its license and its source, away from the repository's LICENSE file.
    if fields.get("license", "").strip() != "MIT":
        failures.append(f"{folder.name}/SKILL.md: license must be MIT")
    for key in METADATA_KEYS:
        if not re.search(rf"^metadata:\n(?:  .*\n)*  {key}: \S", match.group(1) + "\n", re.M):
            failures.append(f"{folder.name}/SKILL.md: metadata has no {key}")


# Return the lines outside fenced code blocks, with their line numbers.
def prose_lines(text: str) -> list[tuple[int, str]]:
    """Skip fenced examples, so their sample links are not checked."""
    lines: list[tuple[int, str]] = []
    fence = ""
    for number, raw in enumerate(text.splitlines(), 1):
        marker = raw.strip()[:3]
        if marker in ("```", "~~~"):
            fence = "" if fence == marker else (fence or marker)
        elif not fence:
            lines.append((number, raw))
    return lines


# Yield each relative link target in one Markdown file, with its line number.
def relative_links(path: Path):
    """Yield (line number, target) for each link that is not a web address or an anchor."""
    for number, line in prose_lines(path.read_text(encoding="utf-8")):
        for match in LINK.finditer(line):
            target = match.group(1).split("#", 1)[0]
            if target and not re.match(r"^[a-z]+:", target):
                yield number, target


# Check each relative link in the skill's Markdown files.
# Templates in assets/ link to paths in the target project, so they are skipped.
def check_links(folder: Path, root: Path, failures: list[str]) -> None:
    """Add a failure for each link whose target does not exist."""
    for path in sorted(folder.rglob("*.md")):
        if "assets" in path.relative_to(folder).parts:
            continue
        for number, target in relative_links(path):
            if not (path.parent / target).exists():
                failures.append(f"{path.relative_to(root)}:{number}: broken link {target}")


# A tools.json "check" value must be a command: the value starts like a command and is not a sentence.
def check_command(where: str, command: object, failures: list[str]) -> None:
    """Add a failure when a check value is not a usable command."""
    values = command.values() if isinstance(command, dict) else [command]
    if isinstance(command, dict) and set(command) - SYSTEMS:
        failures.append(f"{where}: check keys must be {', '.join(sorted(SYSTEMS))}")
    for value in values:
        if not isinstance(value, str) or not value.strip():
            failures.append(f"{where}: check must be a command")
        elif value[0].isupper() or value.rstrip().endswith("."):
            failures.append(f"{where}: check looks like a sentence, not a command: {value[:40]}")


# Check one tool entry of tools.json.
def check_tool(where: str, tool: dict, failures: list[str]) -> None:
    """Add a failure for each missing or wrong field."""
    for field in TOOL_FIELDS:
        if not str(tool.get(field, "")).strip():
            failures.append(f"{where}: no {field}")
    level = tool.get("level")
    if level not in LEVELS:
        failures.append(f"{where}: level must be {', '.join(sorted(LEVELS))}")
    platforms = tool.get("platforms", [])
    if not isinstance(platforms, list) or set(platforms) - SYSTEMS:
        failures.append(f"{where}: platforms must be a list of {', '.join(sorted(SYSTEMS))}")
    check = tool.get("check")
    if level == "manual" and check is not None:
        failures.append(f"{where}: a manual tool has check null")
    elif level in ("required", "recommended"):
        check_command(where, check, failures)


# Check tools.json, when the skill has one.
def check_tools(folder: Path, failures: list[str]) -> None:
    """Add a failure for each tools.json problem."""
    path = folder / "tools.json"
    if not path.is_file():
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        failures.append(f"{folder.name}/tools.json: not valid JSON: {error}")
        return
    tools = data.get("tools") if isinstance(data, dict) else None
    if not isinstance(tools, list):
        failures.append(f"{folder.name}/tools.json: no tools list")
        return
    for index, tool in enumerate(tools):
        name = tool.get("name", f"#{index + 1}") if isinstance(tool, dict) else f"#{index + 1}"
        check_tool(f"{folder.name}/tools.json: {name}", tool if isinstance(tool, dict) else {}, failures)


# Check that each shipped script has a test file in the framework tests folder.
def check_script_tests(skills: Path, tests: Path, failures: list[str]) -> None:
    """Add a failure for each script whose path is not in any test file."""
    test_text = "\n".join(path.read_text(encoding="utf-8") for path in sorted(tests.glob("test_*.py")))
    scripts = [path for path in sorted(skills.glob("*/scripts/*")) if path.is_file()]
    scripts += sorted((skills.parent / "agents").glob("*.py"))
    scripts += sorted((skills.parent / "hooks").glob("*.py"))
    scripts += sorted((skills.parent.parent / "setup").glob("*.py"))
    for script in scripts:
        name = f"{script.parents[1].name}/{script.parent.name}/{script.name}" if script.parent.name == "scripts" else f"{script.parent.name}/{script.name}"
        if name not in test_text:
            failures.append(f"{name}: no test file in the tests folder contains this script's path")


# Check that each script that runs in a project is named where an agent or a hook finds it.
def check_script_use(skills: Path, failures: list[str]) -> None:
    """Add a failure for each shipped script that no instruction, tool list, or hook setting names."""
    framework = skills.parent
    sources = [path for path in sorted(framework.rglob("*")) if path.suffix in (".md", ".json") and path.is_file()]
    sources += [path for path in sorted((framework.parent / "setup" / "templates").glob("*")) if path.is_file()]
    text = "\n".join(path.read_text(encoding="utf-8") for path in sources)
    scripts = [path for path in sorted(skills.glob("*/scripts/*")) if path.is_file()]
    scripts += sorted((framework / "hooks").glob("*.py"))
    for script in scripts:
        if script.name not in text:
            name = f"{script.parents[1].name}/{script.parent.name}/{script.name}"
            failures.append(f"{name}: no instruction, tools.json, or hook setting names this script")


# Check each skill folder, then print the summary.
def main() -> int:
    """Run all checks and return the exit code."""
    parser = argparse.ArgumentParser(description="Check the format of each skill.")
    parser.add_argument("skills", nargs="?", default="framework/skills")
    parser.add_argument("--tests", default=str(Path(__file__).resolve().parents[1] / "tests" / "framework"))
    args = parser.parse_args()
    skills, tests = Path(args.skills), Path(args.tests)
    if not skills.is_dir():
        print(f"Not a folder: {skills}", file=sys.stderr)
        return 2
    failures: list[str] = []
    folders = sorted(p for p in skills.iterdir() if p.is_dir())
    for folder in folders:
        check_front_matter(folder, failures)
        check_links(folder, skills, failures)
        check_tools(folder, failures)
    check_script_tests(skills, tests, failures)
    check_script_use(skills, failures)
    for failure in failures:
        print(f"FAIL {failure}")
    print(f"SKILLS: {len(folders)} skills; {len(failures)} failures.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
