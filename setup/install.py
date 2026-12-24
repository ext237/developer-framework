#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Install the selected skills and role agents into a project, or update an earlier install.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. It runs from a copy of the developer-framework repository,
and it writes into the project that --project names.

Usage:
    install.py --project <folder> [--answers <file>] [--write]

The answers file holds the owner's setup answers. The default is <project>/.agents/setup.json.
Make it from setup/answers-template.json, with the interview in setup/interview.md.

Without --write, the script only prints the plan: each file that it will add, update, keep, or remove.
With --write, it makes the changes, and it records them in the answers file, under "installed".

What the script installs:
- The selected skills: setup/catalog.json maps the answers to skill names. The skills go in
  <project>/.agents/skills/, which Codex reads. For Claude Code, <project>/.claude/skills is a link to
  that folder, so the project has one copy of each skill. On Windows, or when .claude/skills has files
  that the project made or changed, the script copies the skills into .claude/skills instead.
- The role agent sources in <project>/.agents/agents/, with build_agents.py. The script then runs
  build_agents.py, which writes .claude/agents/ and .codex/agents/.
- framework-docs/, the documents for people: manual.md, working-with-agents.md, and inventory.md.
  inventory.md lists each place where setup put framework files. The script writes it again at each install.
- AGENTS.md from setup/templates/AGENTS-template.md, when the project has none. When the project has
  an AGENTS.md, the script writes .agents/AGENTS-framework.md. A person or an agent merges it by hand.
- For a web project with no docs/project/patterns.md: that file, with the framework's default design choices.
  After the install, it belongs to the project. An update never changes it.
- A block of lines in .gitignore, between "# developer-framework start" and "# developer-framework end".
  When the framework files stay out of Git, the block lists them.
- A block of lines in .gitattributes, with the same markers, when the answers need one:
  export-ignore lines keep the framework files out of zip downloads, and "* text=auto" sets line endings.
- With the answers, the docs-repository pre-commit hook, the definition-of-done pre-push hook, and .editorconfig.
  A project file with the same name is kept, and the plan says KEEP.
- For Claude Code, CLAUDE.md with the one line "@AGENTS.md". Claude Code reads AGENTS.md only when the
  project has no CLAUDE.md, so the import makes sure that it reads the framework rules. When the project
  has its own CLAUDE.md without the import, the script keeps the file and the plan tells a person to add it.
- With the claude_hooks answer, for Claude Code: the hooks in .claude/hooks/ and the Claude Code settings
  that use them. The settings go in .claude/settings.json when the framework files are in Git, else in
  .claude/settings.local.json. When the project has its own settings file, the script keeps it and writes
  .agents/claude-settings-framework.json. A person merges it by hand.

An update never overwrites a file that the project changed. The answers file records a fingerprint
of each installed file. A file whose fingerprint no longer matches is kept, and the plan says so.

Exit codes: 0 = no problems, 1 = problems, 2 = wrong arguments or answers.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "framework" / "skills"
AGENTS = ROOT / "framework" / "agents"
HOOKS = ROOT / "framework" / "hooks"
CATALOG = Path(__file__).resolve().parent / "catalog.json"
TEMPLATES = Path(__file__).resolve().parent / "templates"
SKILL_HOME, CLAUDE_SKILLS, LINK_TARGET = ".agents/skills", ".claude/skills", "../.agents/skills"
DEFECT_TRACKERS = ("files", "github")
RUNTIMES = ("claude", "codex")
DOC_GROUPS = {"features": "docs/milestones/", "project": "docs/project/", "defects": "docs/defects/", "incidents": "docs/incidents/",
              "intake": "docs/intake/"}
UNTRACKED_DOC_GROUPS = ("incidents", "intake")  # Git ignores these groups unless the answers say otherwise.
CHART_LEVELS = ("svg", "chartjs", "d3")
UI_DETECTOR = {"ask": "Ask before each merge", "always": "Run before each merge", "never": "Not used"}
DEFAULT_BROWSER_SUPPORT = "Baseline Widely available"
MILESTONE_SECURITY_DOCS = "docs/milestones/*/*/*-SEC.md"
DOCS_FOLDER = "framework-docs/"
GUIDE, MANUAL, INVENTORY = DOCS_FOLDER + "working-with-agents.md", DOCS_FOLDER + "manual.md", DOCS_FOLDER + "inventory.md"
CLAUDE_FILE, CLAUDE_IMPORT = "CLAUDE.md", "@AGENTS.md"
PATTERNS_FILE = "docs/project/patterns.md"
HOOK_FOLDER, HOOK_STATE, SETTINGS_MERGE = ".claude/hooks/", ".claude/hooks/state/", ".agents/claude-settings-framework.json"
WARNINGS_FILE = ".agents/warnings.md"  # The warnings of the pre-push checks, for the owner's review. Git never tracks it.
BLOCK_START, BLOCK_END = "# developer-framework start", "# developer-framework end"
IGNORED = ("__pycache__", ".DS_Store")


# Read the answers, and return the problems that stop the install.
def has_web_ui(answers: dict) -> bool:
    """Return whether the project selects a web interface or web framework."""
    return bool(set(answers.get("interfaces", [])) & {"web", "thunderbird-addon"} or
                set(answers.get("frameworks", [])) & {"wordpress", "react"})


def check_answers(answers: dict, catalog: dict) -> list[str]:
    """Checks each required answer and each option name against the catalog."""
    problems = []
    if not re.fullmatch(r"[A-Z][A-Z0-9]*", answers.get("project_code", "")):
        problems.append("project_code: give upper-case letters and digits, such as DEMO")
    runtimes = answers.get("runtimes", [])
    if not runtimes or set(runtimes) - set(RUNTIMES):
        problems.append(f"runtimes: give one or more of {', '.join(RUNTIMES)}")
    if not answers.get("owners", {}).get("merge"):
        problems.append("owners.merge: give the person who merges changes")
    for group, options in catalog["options"].items():
        unknown = set(answers.get(group, [])) - set(options)
        if unknown:
            problems.append(f"{group}: unknown {', '.join(sorted(unknown))}. Choose from {', '.join(options)}")
    if "charts" in answers.get("features", []) and has_web_ui(answers) and answers.get("chart_level") not in CHART_LEVELS:
        problems.append(f"chart_level: give one of {', '.join(CHART_LEVELS)}, because the features include charts")
    if answers.get("ui_detector", "ask") not in UI_DETECTOR:
        problems.append(f"ui_detector: give one of {', '.join(UI_DETECTOR)}")
    if answers.get("defect_tracker", "github") not in DEFECT_TRACKERS:
        problems.append(f"defect_tracker: give one of {', '.join(DEFECT_TRACKERS)}")
    if not isinstance(answers.get("send_lessons", True), bool):
        problems.append("send_lessons: give true or false")
    if not isinstance(answers.get("notice_issues", False), bool):
        problems.append("notice_issues: give true or false")
    source_dirs = answers.get("source_dirs", [])
    if not isinstance(source_dirs, list) or any(
        not isinstance(folder, str) or not re.fullmatch(r"[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*", folder)
        for folder in source_dirs
    ):
        problems.append("source_dirs: give a list of project-relative folders, such as Sources or app/src")
    known = {path.parent.name for path in SKILLS.glob("*/SKILL.md")}
    for key in ("extra_skills", "exclude_skills"):
        unknown = set(answers.get(key, [])) - known
        if unknown:
            problems.append(f"{key}: no skill named {', '.join(sorted(unknown))}")
    return problems


# Return the skill names for the answers.
def select_skills(answers: dict, catalog: dict) -> list[str]:
    """Core skills, then the skills for each chosen option, then extra skills, without excluded skills."""
    skills = set(catalog["core"])
    for group, options in catalog["options"].items():
        for choice in answers.get(group, []):
            if group == "features" and choice in ("charts", "tree-data"):
                if not has_web_ui(answers):
                    continue
            skills.update(options[choice])
    skills.update(answers.get("extra_skills", []))
    return sorted(skills - set(answers.get("exclude_skills", [])))


# Decide how Claude Code gets the skills: "link", "copy", "skip", or "none" when the project does not use Claude Code.
def claude_skills_mode(project: Path, answers: dict, recorded: dict[str, str]) -> str:
    """A link needs a system that makes links without special rights, so Windows gets a copy.
    A .claude/skills folder that has a file the install did not record, or a changed file, also gets a copy.
    A link to a different folder is skipped, so that the script never writes into that folder."""
    folder = project / CLAUDE_SKILLS
    if "claude" not in answers["runtimes"]:
        return "none"
    if folder.is_symlink():
        return "link" if os.readlink(folder) == LINK_TARGET else "skip"
    if os.name == "nt":
        return "copy"
    if not folder.exists():
        return "link"
    for path in folder.rglob("*"):
        relative = path.relative_to(project).as_posix()
        if path.is_file() and recorded.get(relative) != fingerprint(path):
            return "copy"
    return "link"


# Return True when the answers select the Claude Code hooks. An older answers file has no claude_hooks field.
def uses_hooks(answers: dict) -> bool:
    return bool(answers.get("claude_hooks")) and "claude" in answers.get("runtimes", [])


# Return the project path of the Claude Code settings file that holds the hooks.
def settings_path(answers: dict) -> str:
    """A shared settings file only when the framework files are in Git. Else the hooks would name files
    that the other copies of the project do not have."""
    return ".claude/settings.json" if answers.get("framework_in_git", False) else ".claude/settings.local.json"


# Return each file below a source folder that setup copies: relative path -> source file.
def source_files(folder: Path) -> dict[str, Path]:
    """Skips the files in an ignored folder, such as __pycache__."""
    return {source.relative_to(folder).as_posix(): source for source in sorted(folder.rglob("*"))
            if source.is_file() and not any(part in IGNORED for part in source.parts)}


# Fill the settings template with the stack and source folders from setup.
def settings_text(answers: dict, project: Path | None = None) -> str:
    settings = json.loads((HOOKS / "settings-template.json").read_text(encoding="utf-8"))
    allow = settings["permissions"]["allow"]
    languages = set(answers.get("languages", []))
    paths = [f"/{folder}/**" for folder in answers.get("source_dirs", [])]
    if "swift" in languages or "swiftui" in answers.get("frameworks", []) or "apple-app" in answers.get("interfaces", []):
        allow += [f"Bash({command})" for command in (
            "swift --version", "swift build", "swift build *", "swift test", "swift test *",
            "swift format --version", "swift format lint *", "swift format format *",
            "swift format --in-place *", "swift-format --version", "swift-format lint *",
            "swift-format format *", "swift-format --in-place *",
            "swiftlint version", "swiftlint lint", "swiftlint lint *",
            "xcodebuild -list", "xcodebuild build", "xcodebuild test",
        )]
        paths += ["/Package.swift", "/Sources/**", "/Tests/**"]
        if project is not None:
            for manifest in sorted(project.glob("*/Package.swift")):
                folder = manifest.parent.name
                if re.fullmatch(r"[A-Za-z0-9_-]+", folder) and manifest.is_file():
                    paths += [f"/{folder}/Package.swift", f"/{folder}/Sources/**", f"/{folder}/Tests/**"]
            for app in sorted(project.glob("*/*.xcodeproj")):
                folder, name = app.parent.name, app.stem
                if re.fullmatch(r"[A-Za-z0-9_-]+", folder) and re.fullmatch(r"[A-Za-z0-9_-]+", name):
                    if (app.parent / name).is_dir():
                        paths.append(f"/{folder}/{name}/**")
    if "python" in languages:
        allow += ["Bash(uv run --no-sync pytest)", "Bash(uv run --no-sync ruff check .)"]
        paths.append("/pyproject.toml")
    if languages & {"javascript", "typescript"}:
        allow += ["Bash(npm run build)", "Bash(npm test)"]
        paths.append("/package.json")
    allow += [f"Edit({path})" for path in paths]
    settings["permissions"]["allow"] = list(dict.fromkeys(allow))
    return json.dumps(settings, indent=4) + "\n"


# Return each managed file by project path, with its source path or generated text.
def managed_files(answers: dict, skills: list[str], mode: str, project: Path | None = None) -> dict[str, Path | str]:
    """The skills in .agents/skills/, and a copy in .claude/skills/ for the copy mode. Then the agent sources
    with the builder, and the optional root files."""
    files: dict[str, Path | str] = {}
    folders = [SKILL_HOME] + ([CLAUDE_SKILLS] if mode == "copy" else [])
    for folder in folders:
        for skill in skills:
            files.update({f"{folder}/{skill}/{relative}": source for relative, source in source_files(SKILLS / skill).items()})
    files.update({f".agents/agents/{relative}": source for relative, source in source_files(AGENTS).items()})
    files[GUIDE] = TEMPLATES / "WORKING-WITH-AGENTS.md"
    files[MANUAL] = ROOT / "framework" / "manual.md"
    if "claude" in answers["runtimes"]:
        files[CLAUDE_FILE] = TEMPLATES / "CLAUDE-template.md"
    if uses_hooks(answers):
        files[HOOK_FOLDER + "hooks.py"] = HOOKS / "hooks.py"
        files[HOOK_FOLDER + "checks.json"] = HOOKS / "checks.json"
        files[settings_path(answers)] = settings_text(answers, project)
    if answers.get("editorconfig"):
        files[".editorconfig"] = TEMPLATES / "editorconfig"
    return files


# Return the fingerprint of one file.
def fingerprint(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# Decide what to do with each managed file. An update keeps each file that the project changed.
def plan_files(project: Path, files: dict[str, Path | str], recorded: dict[str, str]) -> list[tuple[str, str, Path | str | None]]:
    """Returns (action, project path, source) for each file. Actions: ADD, UPDATE, SAME, KEEP, REMOVE, LEFT."""
    plan = []
    for relative, source in files.items():
        target = project / relative
        if not target.exists():
            plan.append(("ADD", relative, source))
            continue
        current = fingerprint(target)
        new = text_fingerprint(source) if isinstance(source, str) else fingerprint(source)
        if current == new:
            plan.append(("SAME", relative, source))
        elif recorded.get(relative) == current:
            plan.append(("UPDATE", relative, source))
        else:
            plan.append(("KEEP", relative, source))
    for relative, old in sorted(recorded.items()):
        target = project / relative
        if relative not in files and target.is_file():
            plan.append(("REMOVE" if fingerprint(target) == old else "LEFT", relative, None))
    return plan


# Return the text of the project's AGENTS.md, with the answers filled in.
def agents_text(answers: dict) -> str:
    """Fills the template's [square bracket] fields that the answers give, and removes the setup note."""
    text = (TEMPLATES / "AGENTS-template.md").read_text(encoding="utf-8")
    text = re.sub(r"^Setup copies this file.*\n", "", text, flags=re.M)
    # The browser support line applies only to a project with web pages. The html skill marks such a project.
    # The detector line applies only to a project with interface code.
    skills = select_skills(answers, json.loads(CATALOG.read_text(encoding="utf-8")))
    if "ui-design" in skills:
        text = text.replace("[Ask before each merge]", UI_DETECTOR[answers.get("ui_detector", "ask")], 1)
    else:
        text = re.sub(r"^- \*\*Generic UI detector:\*\* .*\n", "", text, flags=re.M)
    if "html" in skills:
        text = text.replace("[Baseline Widely available]", answers.get("browser_support") or DEFAULT_BROWSER_SUPPORT, 1)
    else:
        text = re.sub(r"^- \*\*Browser support:\*\* .*\n", "", text, flags=re.M)
    folders = f"`{SKILL_HOME}/`"
    if "claude" in answers["runtimes"]:
        folders += f". Claude Code reads `{CLAUDE_SKILLS}/`: a link to `{SKILL_HOME}/`, or a copy on Windows"
    owners = answers.get("owners", {})
    protection = "Enforced by the platform" if answers.get("branch_protection") == "enforced" else "Written rule only"
    tracker = "Files in `docs/defects/`"
    if answers.get("defect_tracker", "github") == "github":
        asking = "without asking" if answers.get("issues_without_asking") else "after the owner approves each draft"
        tracker = f"GitHub issues. Agents create issues {asking}"
    lessons = ("Sent. Agents send each Repeated lesson to the framework repository without asking"
               if answers.get("send_lessons", True) else "Kept in `docs/project/lessons.md`. Agents do not send them")
    notices = ("In `agent-logs/notices.md`, and as GitHub issues with the label `agent-notice`"
               if answers.get("notice_issues") else "In `agent-logs/notices.md`")
    for field, value in (("[Project name]", answers.get("project_name") or answers["project_code"]),
                         ("[JAMES]", answers["project_code"]),
                         ("[Enforced by the platform, or Written rule only]", protection),
                         ("[Files in `docs/defects/`, or GitHub issues]", tracker),
                         ("[Sent, or Kept in `docs/project/lessons.md`]", lessons),
                         ("[In `agent-logs/notices.md`, and as GitHub issues]", notices),
                         ("[name]. The author", f"{owners['merge']}. The author"),
                         ("[name]", owners.get("release") or owners["merge"])):
        text = text.replace(field, value, 1)
    return re.sub(r"\*\*Skills folders:\*\* .*", "**Skills folders:** " + folders + ".", text)


# Return the paths of the framework files in a project, for .gitignore and .gitattributes.
def framework_paths(answers: dict) -> list[str]:
    """The project's own documents and settings are not in the list. Example: .claude/settings.json.
    .claude/skills has no end slash, so that the pattern also matches a link."""
    paths = [".agents/"]
    if "claude" in answers["runtimes"]:
        paths += [CLAUDE_SKILLS, ".claude/agents/"] + ([HOOK_FOLDER] if uses_hooks(answers) else [])
    if "codex" in answers["runtimes"]:
        paths.append(".codex/agents/")
    return paths + ["AGENTS.md", DOCS_FOLDER] + ([CLAUDE_FILE] if "claude" in answers["runtimes"] else [])


# Return the .gitignore block for the answers.
def gitignore_block(answers: dict, own_claude_file: bool = False) -> str:
    """Ignores the framework files when Git does not track them, the document groups that Git does not track,
    the SEC documents when Git does not track them, the test run records unless kept, and the warnings file.
    own_claude_file: the project has its own CLAUDE.md. Git must still track that file."""
    lines = [BLOCK_START]
    if not answers.get("framework_in_git", False):
        paths = [path for path in framework_paths(answers) if not (own_claude_file and path == CLAUDE_FILE)]
        lines += paths + ([settings_path(answers)] if uses_hooks(answers) else [])
    else:
        lines += [] if answers.get("keep_test_runs") else [".agents/runs/"]
        lines += [WARNINGS_FILE]
        lines += [HOOK_STATE] if uses_hooks(answers) else []
    tracks = answers.get("git_tracks", {})
    lines += [path for group, path in DOC_GROUPS.items() if not tracks.get(group, group not in UNTRACKED_DOC_GROUPS)]
    if tracks.get("features", True) and not tracks.get("security_docs", True):
        lines.append(MILESTONE_SECURITY_DOCS)
    return "\n".join(lines + [BLOCK_END]) + "\n"


# Return the .gitattributes block for the answers, or an empty text when the answers need no block.
def gitattributes_block(answers: dict) -> str:
    """Line endings when the answers select them. Export-ignore lines for the framework files when Git tracks
    them and the zip downloads leave them out."""
    lines = []
    if answers.get("gitattributes"):
        lines.append((TEMPLATES / "gitattributes").read_text(encoding="utf-8").strip())
    if answers.get("framework_in_git", False) and not answers.get("framework_in_archives", False):
        lines += [f"{path} export-ignore" for path in framework_paths(answers)]
    return "\n".join([BLOCK_START, *lines, BLOCK_END]) + "\n" if lines else ""


# Return the new text of .gitignore or .gitattributes, with the block added, replaced, or removed.
def gitignore_text(current: str, block: str) -> str:
    pattern = re.compile(re.escape(BLOCK_START) + r".*?" + re.escape(BLOCK_END) + r"\n?", re.S)
    if pattern.search(current):
        return pattern.sub(block, current)
    if not block:
        return current
    return current + ("\n" if current and not current.endswith("\n") else "") + block


# Return the pre-commit hook text, with the checker path for the first runtime.
def hook_text(answers: dict) -> str:
    source = (SKILLS / "docs-repository" / "assets" / "pre-commit-template.sh").read_text(encoding="utf-8")
    checker = f"{SKILL_HOME}/docs-repository/scripts/check_docs.py"
    return re.sub(r'^CHECKER=".*"$', f'CHECKER="{checker}"', source, flags=re.M)


# Return the pre-push hook text, with the merge checks path for the first runtime.
def push_hook_text() -> str:
    source = (SKILLS / "definition-of-done" / "assets" / "pre-push-template.sh").read_text(encoding="utf-8")
    checks = f"{SKILL_HOME}/definition-of-done/scripts/merge_checks.py"
    return re.sub(r'^CHECKS=".*"$', f'CHECKS="{checks}"', source, flags=re.M)


# Return the fingerprint of a text.
def text_fingerprint(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# Return the planned change to AGENTS.md. The record has the fingerprints of the last installed file and text.
def plan_agents_file(project: Path, answers: dict, recorded: dict) -> tuple[str, str, str]:
    """ADD when the project has no AGENTS.md. UPDATE or SAME when the project did not change the installed file.
    KEEP when the project changed the file and the framework text did not change. Else MERGE: the script
    writes .agents/AGENTS-framework.md, and a person merges it by hand. AGENTS.md is never overwritten."""
    text, target = agents_text(answers), project / "AGENTS.md"
    if not target.exists():
        return ("ADD", "AGENTS.md", text)
    current = fingerprint(target)
    if current == text_fingerprint(text):
        return ("SAME", "AGENTS.md", text)
    if current == recorded.get("file"):
        return ("UPDATE", "AGENTS.md", text)
    if text_fingerprint(text) == recorded.get("text"):
        return ("KEEP", "AGENTS.md", text)
    return ("MERGE", ".agents/AGENTS-framework.md", text)


# Return the planned change to the pattern register, the design choices of a web project.
def plan_patterns_file(project: Path, answers: dict) -> list[tuple[str, str, str]]:
    """Add a platform-appropriate register. Never overwrite a project register."""
    web = "web" in answers.get("interfaces", [])
    apple = "apple-app" in answers.get("interfaces", []) or "swiftui" in answers.get("frameworks", [])
    if not web and not apple:
        return []
    name = "platform-patterns-template.md" if apple else "patterns-template.md"
    template = SKILLS / "docs-project" / "assets" / name
    blocks = template.read_text(encoding="utf-8").split("\n\n")
    text = "\n\n".join(block for block in blocks if not block.startswith("Save the copy as"))
    return [("SAME" if (project / PATTERNS_FILE).exists() else "ADD", PATTERNS_FILE, text)]


# Return the planned changes to the root files: AGENTS.md, .gitignore, .gitattributes, and the Git hooks.
def plan_root_files(project: Path, answers: dict, recorded: dict | None = None) -> list[tuple[str, str, str]]:
    """Returns (action, project path, new text). recorded is the AGENTS.md part of the install record."""
    plan = [plan_agents_file(project, answers, recorded or {})]
    gitignore = project / ".gitignore"
    current = gitignore.read_text(encoding="utf-8") if gitignore.exists() else ""
    claude_file = project / CLAUDE_FILE
    own_claude_file = claude_file.is_file() and fingerprint(claude_file) != fingerprint(TEMPLATES / "CLAUDE-template.md")
    new = gitignore_text(current, gitignore_block(answers, own_claude_file))
    plan.append(("SAME" if new == current else "UPDATE" if current else "ADD", ".gitignore", new))
    attributes = project / ".gitattributes"
    current = attributes.read_text(encoding="utf-8") if attributes.exists() else ""
    new = gitignore_text(current, gitattributes_block(answers))
    if new != current or current:
        plan.append(("SAME" if new == current else "UPDATE" if current else "ADD", ".gitattributes", new))
    if answers.get("pre_commit_hook"):
        hook = project / ".git" / "hooks" / "pre-commit"
        if not (project / ".git").is_dir():
            plan.append(("SKIP", ".git/hooks/pre-commit", "the project is not a Git repository"))
        elif hook.exists() and "docs-repository hook" not in hook.read_text(encoding="utf-8", errors="replace"):
            plan.append(("SKIP", ".git/hooks/pre-commit", "the project has its own hook; merge by hand"))
        else:
            plan.append(("ADD", ".git/hooks/pre-commit", hook_text(answers)))
    if answers.get("pre_push_hook"):
        hook = project / ".git" / "hooks" / "pre-push"
        if not (project / ".git").is_dir():
            plan.append(("SKIP", ".git/hooks/pre-push", "the project is not a Git repository"))
        elif hook.exists() and "definition-of-done hook" not in hook.read_text(encoding="utf-8", errors="replace"):
            plan.append(("SKIP", ".git/hooks/pre-push", "the project has its own hook; merge by hand"))
        else:
            plan.append(("ADD", ".git/hooks/pre-push", push_hook_text()))
    return plan + plan_patterns_file(project, answers)


def add_local_allow_rules(project: Path, files: list, generated: str) -> list[str]:
    """Append setup allow and approval rules to project-owned local settings."""
    relative = ".claude/settings.local.json"
    for index, (action, path, _) in enumerate(files):
        if action != "KEEP" or path != relative:
            continue
        target = project / relative
        try:
            if target.is_symlink():
                return []
            settings = json.loads(target.read_text(encoding="utf-8"))
            if not isinstance(settings, dict):
                return []
            permissions = settings.setdefault("permissions", {})
            if not isinstance(permissions, dict):
                return []
            allow = permissions.setdefault("allow", [])
            if not isinstance(allow, list) or any(not isinstance(rule, str) for rule in allow):
                return []
            ask = permissions.setdefault("ask", [])
            if not isinstance(ask, list):
                return []
        except (OSError, ValueError):
            return []
        defaults = json.loads(generated)["permissions"]
        missing = [rule for rule in defaults["allow"] if rule not in allow]
        missing_ask = [rule for rule in defaults["ask"] if rule not in ask]
        if missing or missing_ask:
            allow.extend(missing)
            ask.extend(missing_ask)
            files[index] = ("ALLOW", relative, json.dumps(settings, indent=4) + "\n")
        return missing
    return []


# The deny rules that earlier framework versions wrote. The current template asks the owner to confirm these actions,
# so that the coordinator can do them when the owner asks. The guard hook still blocks the role agents.
MOVED_DENY = (
    "Edit(.agents/agents/**)", "Edit(.agents/agents/*/**)", "Edit(.agents/agents/build_agents.py)",
    "Edit(.claude/hooks/**)", "Edit(.claude/settings.json)", "Edit(.claude/skills/**)", "Edit(.claude/agents/**)",
    "Edit(.codex/agents/**)", "Edit(.agents/skills/**)", "Edit(.agents/hooks.json)",
    "Bash(git push *)", "Bash(gh pr merge *)", "Bash(gh release create *)", "Bash(npm publish *)",
    "Bash(vercel *)", "Bash(npx vercel *)", "Bash(netlify deploy *)",
)


def migrate_model_permissions(project: Path, files: list, generated: str) -> list[str]:
    """Move the old framework deny rules in project-owned settings to the ask list. The rules for secrets stay in deny."""
    template = json.loads(generated)["permissions"]
    settings_paths = (".claude/settings.json", ".claude/settings.local.json")
    candidates = [(index, action, relative, source)
                  for index, (action, relative, source) in enumerate(files)
                  if relative in settings_paths and action in ("KEEP", "ALLOW", "LEFT")]
    planned_paths = {relative for _, relative, _ in files}
    candidates.extend((None, "KEEP", relative, None) for relative in settings_paths
                      if relative not in planned_paths and (project / relative).is_file())
    updated = []
    for index, action, relative, source in candidates:
        target = project / relative
        try:
            if target.is_symlink():
                continue
            text = source if action == "ALLOW" else target.read_text(encoding="utf-8")
            settings = json.loads(text)
            permissions = settings["permissions"]
            deny = permissions.get("deny", [])
            ask = permissions.get("ask", [])
            if not isinstance(deny, list) or not any(rule in MOVED_DENY for rule in deny) or not isinstance(ask, list):
                continue
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
        permissions["deny"] = [rule for rule in deny if rule not in MOVED_DENY]
        permissions["ask"] = [*ask, *(rule for rule in template["ask"] if rule not in ask)]
        change = ("PERMS", relative, json.dumps(settings, indent=4) + "\n")
        if index is None:
            files.append(change)
        else:
            files[index] = change
        updated.append(relative)
    return updated


# Return the planned merge file for the Claude Code settings, when the project keeps its own settings file.
def plan_settings_merge(project: Path, files: list[tuple[str, str, Path | str | None]], answers: dict, recorded: str) -> list[tuple[str, str, str]]:
    """The script never overwrites the project's settings. It writes the framework settings to a separate file
    for a merge by hand. recorded is the fingerprint of the framework settings at the last install. When the
    framework settings did not change after that install, the plan says SAME and writes nothing."""
    if not uses_hooks(answers):
        return []
    for action, relative, source in files:
        if relative == settings_path(answers) and action == "KEEP" and isinstance(source, str):
            if relative == ".claude/settings.local.json":
                try:
                    current = json.loads((project / relative).read_text(encoding="utf-8"))
                    proposed = json.loads(source)
                    current["permissions"].pop("allow", None)
                    proposed["permissions"].pop("allow", None)
                    current_ask = current["permissions"].pop("ask", [])
                    proposed["permissions"].pop("ask", None)
                    if isinstance(current_ask, list) and current == proposed:
                        return []
                except (OSError, ValueError, KeyError, TypeError, AttributeError):
                    pass
            return [("SAME" if text_fingerprint(source) == recorded else "MERGE", SETTINGS_MERGE, source)]
    return []


# Return the notes for the end of the plan: the changed framework files, and a CLAUDE.md that does not import AGENTS.md.
def plan_notes(project: Path, answers: dict, files: list[tuple[str, str, Path | str | None]]) -> list[str]:
    """A CLAUDE.md, .claude/CLAUDE.md, or CLAUDE.local.md makes Claude Code skip AGENTS.md, unless one of them imports it.
    The CLAUDE.md that the script installs has the import."""
    notes = [f"{relative} was changed in the project. Compare it with the framework copy by hand."
             for action, relative, _ in files if action in ("KEEP", "LEFT") and relative != CLAUDE_FILE]
    installs_import = any(relative == CLAUDE_FILE and action in ("ADD", "UPDATE", "SAME") for action, relative, _ in files)
    if "claude" in answers["runtimes"] and not installs_import:
        found = [name for name in (CLAUDE_FILE, ".claude/CLAUDE.md", "CLAUDE.local.md") if (project / name).is_file()]
        texts = [(project / name).read_text(encoding="utf-8", errors="replace") for name in found]
        if found and not any(re.search(r"^\s*" + re.escape(CLAUDE_IMPORT) + r"\s*$", text, re.M) for text in texts):
            notes.append(f"{', '.join(found)} does not import AGENTS.md. Claude Code then skips the framework rules. "
                         f"Add the line {CLAUDE_IMPORT} at the top of {found[0]}.")
    return notes


# Run build_agents.py in the project, for the selected runtimes and language skills.
def build_agents(project: Path, answers: dict, skills: list[str], catalog: dict, write: bool) -> int:
    """With --write, runs the installed copy in the project folder with project paths, so the agent files
    name no path on this computer, and the project can run the builder again later.
    Without --write, runs the framework copy as a plan."""
    if write:
        builder, source, installed = ".agents/agents/build_agents.py", ".agents/agents", SKILL_HOME
    else:
        builder, source, installed = str(AGENTS / "build_agents.py"), str(AGENTS), str(SKILLS)
    command = [sys.executable, "-I", builder, "--source", source, "--skills", installed, "--root", ".",
               "--project-skills", ",".join(skill for skill in skills if skill in catalog["project_skills"]), "--allow-missing"]
    for runtime in answers["runtimes"]:
        command += ["--target", runtime]
    return subprocess.run(command + (["--write"] if write else []), cwd=project, check=False).returncode


# Return the source repository address and commit, for the install record.
def source_version() -> dict:
    def git(*arguments: str) -> str:
        result = subprocess.run(["git", *arguments], cwd=ROOT, capture_output=True, text=True, check=False)
        return result.stdout.strip() if result.returncode == 0 else "unknown"
    return {"source": git("remote", "get-url", "origin"), "commit": git("rev-parse", "HEAD")}


# Remove each empty folder from one folder up to the project root, after a removed skill.
def remove_empty_folders(folder: Path, project: Path) -> None:
    while folder != project and folder.is_dir() and not any(folder.iterdir()):
        folder.rmdir()
        folder = folder.parent


# Return the AGENTS.md part of the install record: the fingerprints of the installed file and of the framework text.
def agents_record(project: Path, plan: tuple[str, str, str], record: dict) -> dict:
    """After a MERGE or a KEEP, the file fingerprint stays the old one, so the project copy is not overwritten later."""
    action, _, text = plan
    old = record.get("installed", {}).get("agents_md", {})
    if action in ("ADD", "UPDATE", "SAME"):
        return {"file": fingerprint(project / "AGENTS.md"), "text": text_fingerprint(text)}
    return {"file": old.get("file", ""), "text": text_fingerprint(text)}


# Return the planned change to the .claude/skills link.
def plan_link(project: Path, mode: str) -> tuple[str, str, str] | None:
    """LINK makes the link, SAME keeps it, and REMOVE deletes a link that the project no longer needs."""
    folder = project / CLAUDE_SKILLS
    if mode == "link":
        return ("SAME" if folder.is_symlink() else "LINK", CLAUDE_SKILLS, LINK_TARGET)
    if mode == "skip":
        return ("SKIP", CLAUDE_SKILLS, f"the link goes to {os.readlink(folder)}, not {LINK_TARGET}; correct the link by hand")
    if folder.is_symlink() and os.readlink(folder) == LINK_TARGET:
        return ("REMOVE", CLAUDE_SKILLS, "")
    return None


# Apply the planned link change for .claude/skills.
def apply_link(target: Path, action: str, link_target: str) -> None:
    """The removed skill files left the old .claude/skills folder empty, or the folder did not exist."""
    if action == "LINK":
        if target.is_dir():
            target.rmdir()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.symlink_to(link_target, target_is_directory=True)
    elif action == "REMOVE":
        target.unlink()


# Write one root file. Make the Git hooks executable.
def write_root_file(project: Path, relative: str, text: str) -> None:
    target = project / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="\n")
    if relative in (".git/hooks/pre-commit", ".git/hooks/pre-push"):
        target.chmod(0o755)


# Apply the plan: copy, remove, and write the files.
def apply(project: Path, files: list[tuple[str, str, Path | str | None]], roots: list[tuple[str, str, str]]) -> None:
    for action, relative, source in files:
        target = project / relative
        if action in ("ADD", "UPDATE", "ALLOW", "PERMS"):
            if isinstance(source, str):
                write_root_file(project, relative, source)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
        elif action == "REMOVE":
            target.unlink()
            remove_empty_folders(target.parent, project)
    for action, relative, text in roots:
        if relative == CLAUDE_SKILLS:
            apply_link(project / relative, action, text)
        elif action in ("ADD", "UPDATE", "MERGE"):
            write_root_file(project, relative, text)


# Read the answers file. Return the record and the catalog, or None after an error message.
def load_answers(project: Path, answers_path: Path) -> tuple[dict, dict] | None:
    if not project.is_dir() or not answers_path.is_file():
        print(f"ERROR no project folder {project}, or no answers file {answers_path}", file=sys.stderr)
        return None
    record = json.loads(answers_path.read_text(encoding="utf-8"))
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    problems = check_answers(record.get("answers", {}), catalog)
    for problem in problems:
        print(f"ANSWER {problem}", file=sys.stderr)
    return None if problems else (record, catalog)


# Print each line of the plan. Give the skill files as one count.
def print_plan(skills: list[str], files: list[tuple[str, str, Path | str | None]], roots: list[tuple[str, str, str]], notes: list[str]) -> None:
    print(f"SKILLS {', '.join(skills)}")
    for action, relative, _ in files:
        if action != "SAME" and not (action == "ADD" and "/skills/" in relative):
            print(f"{action:6} {relative}")
    added = sum(1 for action, relative, _ in files if action == "ADD" and "/skills/" in relative)
    print(f"ADD    {added} skill files")
    for action, relative, text in roots:
        if action != "SAME":
            print(f"{action:6} {relative}" + (f": {text}" if action == "SKIP" else f" -> {text}" if action == "LINK" else ""))
    for note in notes:
        print(f"NOTE   {note}")


# Write the install record to the answers file: the source version, the skills, and the file fingerprints.
def record_install(project: Path, answers_path: Path, record: dict, install: tuple[list[str], str, list, list]) -> None:
    """install: the skills, the Claude Code skills mode, the planned files, and the planned root files."""
    skills, mode, files, roots = install
    recorded = record.get("installed", {}).get("files", {})
    installed = {relative: fingerprint(project / relative) for action, relative, _ in files
                 if action in ("ADD", "UPDATE", "SAME")}
    installed.update({relative: recorded[relative] for action, relative, _ in files if action in ("KEEP", "ALLOW", "PERMS") and recorded.get(relative)})
    record["installed"] = {**source_version(), "date": datetime.date.today().isoformat(), "skills": skills,
                           "files": installed, "agents_md": agents_record(project, roots[0], record), "claude_skills": mode}
    if uses_hooks(record.get("answers", {})):
        record["installed"]["claude_settings"] = text_fingerprint(settings_text(record["answers"], project))
    answers_path.parent.mkdir(parents=True, exist_ok=True)
    answers_path.write_text(json.dumps(record, indent=4) + "\n", encoding="utf-8")


# Write framework-docs/inventory.md: each place in the project where setup put framework files.
def write_inventory(project: Path, answers: dict, skills: list[str]) -> None:
    """The list comes from the files on disk after the install, so it is correct also after a merge by hand."""
    places = [
        (".agents/skills/", f"The skills: {', '.join(skills)}"),
        (".agents/agents/", "The sources of the role agents"),
        (".agents/setup.json", "Your setup answers, and the record of this install"),
        (".agents/AGENTS-framework.md", "The framework rules, to merge by hand into AGENTS.md. Delete it after the merge"),
        (".agents/claude-settings-framework.json", "The framework hook settings, to merge by hand into your Claude Code settings"),
        (CLAUDE_SKILLS, "The skills for Claude Code: a link to .agents/skills/, or a copy"),
        (".claude/agents/", "The role agents for Claude Code"),
        (HOOK_FOLDER, "The Claude Code hooks and their rules"),
        (settings_path(answers), "The Claude Code settings that start the hooks"),
        (".codex/agents/", "The role agents for Codex"),
        ("AGENTS.md", "The rules that each agent reads at the start of a session"),
        (CLAUDE_FILE, "One line for Claude Code: read AGENTS.md"),
        (DOCS_FOLDER, "The documents for people: this inventory, the manual, and the guide"),
        (".git/hooks/pre-push", "The pre-push hook: the merge checks before each push"),
        (".git/hooks/pre-commit", "The pre-commit hook: the document checks before each commit"),
    ]
    rows = []
    for relative, purpose in places:
        path = project / relative.rstrip("/")
        if path.is_symlink():
            rows.append(f"| `{relative}` | {purpose} | link |")
        elif path.is_dir():
            count = sum(1 for item in path.rglob('*') if item.is_file())
            # On the first install, the inventory is not on disk yet. Count it too.
            count += 1 if relative == DOCS_FOLDER and not (project / INVENTORY).exists() else 0
            rows.append(f"| `{relative}` | {purpose} | {count} |")
        elif path.is_file() or relative == INVENTORY:
            rows.append(f"| `{relative}` | {purpose} | 1 |")
    text = ("# Framework file inventory\n\n"
            f"Setup wrote this file on {datetime.date.today().isoformat()}. It lists each place where setup put framework files in this project.\n"
            "Setup writes this file again at each install. Do not edit it.\n\n"
            "| Location | What it holds | Files |\n| --- | --- | --- |\n" + "\n".join(rows) + "\n\n"
            "Setup also adds a block of lines to `.gitignore`, and sometimes to `.gitattributes`. The block starts with "
            "`# developer-framework start`.\n")
    target = project / INVENTORY
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


# Read the arguments, make the plan, print it, and apply it with --write.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--answers", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    project = args.project.resolve()
    answers_path = args.answers or project / ".agents" / "setup.json"
    loaded = load_answers(project, answers_path)
    if loaded is None:
        return 2
    record, catalog = loaded
    answers, installed = record.get("answers", {}), record.get("installed", {})

    # Make the plan and print it.
    skills = select_skills(answers, catalog)
    recorded = installed.get("files", {})
    mode = claude_skills_mode(project, answers, recorded)
    managed = managed_files(answers, skills, mode, project)
    files = plan_files(project, managed, recorded)
    roots = plan_root_files(project, answers, installed.get("agents_md", {}))
    roots += plan_settings_merge(project, files, answers, installed.get("claude_settings", ""))
    settings = managed.get(settings_path(answers))
    added = add_local_allow_rules(project, files, settings) if isinstance(settings, str) else []
    migrations = migrate_model_permissions(project, files, settings) if isinstance(settings, str) else []
    link = plan_link(project, mode)
    if link:
        roots.append(link)
    notes = plan_notes(project, answers, files)
    local_settings = ".claude/settings.local.json"
    if settings_path(answers) == local_settings and not any(path == SETTINGS_MERGE for _, path, _ in roots):
        notes = [note for note in notes if not note.startswith(f"{local_settings} was changed in the project.")]
    print_plan(skills, files, roots, notes)

    for relative in migrations:
        print(f"NOTE   {relative}: replace Edit(.agents/agents/**) with role-file and builder denies.")
        print("NOTE   Claude Code asks for approval to edit .agents/agents/models.json.")

    if isinstance(settings, str):
        defaults = json.loads(settings)["permissions"]
        for rule in defaults["allow"]:
            prefix = "ALLOW+" if rule in added else "ALLOW "
            print(f"{prefix} {rule}")
        for rule in defaults["ask"]:
            print(f"ASK    {rule}")

    # Apply the plan, build the agent files, and record the install.
    if args.write:
        apply(project, files, roots)
    sys.stdout.flush()
    status = build_agents(project, answers, skills, catalog, args.write)
    if args.write:
        record_install(project, answers_path, record, (skills, mode, files, roots))
        write_inventory(project, answers, skills)
        print(f"WRITE  {INVENTORY}")
    result = "written" if args.write else "plan only; add --write to install"
    print(f"SETUP: {len(skills)} skills for {', '.join(answers['runtimes'])}; Claude Code skills: {mode}; {result}.")
    return 1 if status else 0


if __name__ == "__main__":
    sys.exit(main())
