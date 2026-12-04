#!/usr/bin/env python3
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
- The selected skills: setup/catalog.json maps the answers to skill names.
  Claude Code: <project>/.claude/skills/. Codex: <project>/.agents/skills/.
- The role agent sources in <project>/.agents/agents/, with build_agents.py. The script then runs
  build_agents.py, which writes .claude/agents/ and .codex/agents/.
- AGENTS.md from setup/templates/AGENTS-template.md, when the project has none. When the project has
  an AGENTS.md, the script writes .agents/AGENTS-framework.md. A person or an agent merges it by hand.
- A block of lines in .gitignore, between "# developer-framework start" and "# developer-framework end".
- With the answers, the docs-repository pre-commit hook, .editorconfig, and .gitattributes.
  A project file with the same name is kept, and the plan says KEEP.

An update never overwrites a file that the project changed. The answers file records a fingerprint
of each installed file. A file whose fingerprint no longer matches is kept, and the plan says so.

Exit codes: 0 = no problems, 1 = problems, 2 = wrong arguments or answers.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "framework" / "skills"
AGENTS = ROOT / "framework" / "agents"
CATALOG = Path(__file__).resolve().parent / "catalog.json"
TEMPLATES = Path(__file__).resolve().parent / "templates"
SKILL_FOLDERS = {"claude": ".claude/skills", "codex": ".agents/skills"}
RUNTIMES = ("claude", "codex")
DOC_GROUPS = {"features": "docs/features/", "project": "docs/project/", "defects": "docs/defects/", "incidents": "docs/incidents/"}
CHART_LEVELS = ("svg", "chartjs", "d3")
SECURITY_DOCS = "docs/features/*/*-SEC.md"
BLOCK_START, BLOCK_END = "# developer-framework start", "# developer-framework end"
IGNORED = ("__pycache__", ".DS_Store")


# Read the answers, and return the problems that stop the install.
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
    if "charts" in answers.get("features", []) and answers.get("chart_level") not in CHART_LEVELS:
        problems.append(f"chart_level: give one of {', '.join(CHART_LEVELS)}, because the features include charts")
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
            skills.update(options[choice])
    skills.update(answers.get("extra_skills", []))
    return sorted(skills - set(answers.get("exclude_skills", [])))


# Return each file that the install manages: project path -> source file.
def managed_files(answers: dict, skills: list[str]) -> dict[str, Path]:
    """Skills for each runtime, the agent sources with the builder, and the optional root files."""
    files: dict[str, Path] = {}
    for runtime in answers["runtimes"]:
        for skill in skills:
            for source in sorted((SKILLS / skill).rglob("*")):
                if source.is_file() and not any(part in IGNORED for part in source.parts):
                    files[f"{SKILL_FOLDERS[runtime]}/{skill}/{source.relative_to(SKILLS / skill).as_posix()}"] = source
    for source in sorted(AGENTS.rglob("*")):
        if source.is_file() and not any(part in IGNORED for part in source.parts):
            files[f".agents/agents/{source.relative_to(AGENTS).as_posix()}"] = source
    if answers.get("editorconfig"):
        files[".editorconfig"] = TEMPLATES / "editorconfig"
    if answers.get("gitattributes"):
        files[".gitattributes"] = TEMPLATES / "gitattributes"
    return files


# Return the fingerprint of one file.
def fingerprint(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# Decide what to do with each managed file. An update keeps each file that the project changed.
def plan_files(project: Path, files: dict[str, Path], recorded: dict[str, str]) -> list[tuple[str, str, Path | None]]:
    """Returns (action, project path, source) for each file. Actions: ADD, UPDATE, SAME, KEEP, REMOVE, LEFT."""
    plan = []
    for relative, source in files.items():
        target = project / relative
        if not target.exists():
            plan.append(("ADD", relative, source))
            continue
        current, new = fingerprint(target), fingerprint(source)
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
    folders = [f"`{SKILL_FOLDERS[runtime]}/` for {'Claude Code' if runtime == 'claude' else 'Codex'}" for runtime in answers["runtimes"]]
    owners = answers.get("owners", {})
    protection = "Enforced by the platform" if answers.get("branch_protection") == "enforced" else "Written rule only"
    for field, value in (("[Project name]", answers.get("project_name") or answers["project_code"]),
                         ("[JAMES]", answers["project_code"]),
                         ("[Enforced by the platform, or Written rule only]", protection),
                         ("[name]. The author", f"{owners['merge']}. The author"),
                         ("[name]", owners.get("release") or owners["merge"])):
        text = text.replace(field, value, 1)
    return re.sub(r"\*\*Skills folders:\*\* .*", "**Skills folders:** " + ". ".join(folders) + ".", text)


# Return the .gitignore block for the answers.
def gitignore_block(answers: dict) -> str:
    """Ignores the document groups that Git does not track, the SEC documents when Git does not track them,
    and the test run records unless kept."""
    lines = [BLOCK_START]
    if not answers.get("keep_test_runs"):
        lines.append(".agents/runs/")
    tracks = answers.get("git_tracks", {})
    lines += [path for group, path in DOC_GROUPS.items() if not tracks.get(group, group != "incidents")]
    if tracks.get("features", True) and not tracks.get("security_docs", True):
        lines.append(SECURITY_DOCS)
    return "\n".join(lines + [BLOCK_END]) + "\n"


# Return the new .gitignore text, with the block added or replaced.
def gitignore_text(current: str, block: str) -> str:
    pattern = re.compile(re.escape(BLOCK_START) + r".*?" + re.escape(BLOCK_END) + r"\n?", re.S)
    if pattern.search(current):
        return pattern.sub(block, current)
    return current + ("\n" if current and not current.endswith("\n") else "") + block


# Return the pre-commit hook text, with the checker path for the first runtime.
def hook_text(answers: dict) -> str:
    source = (SKILLS / "docs-repository" / "assets" / "pre-commit-template.sh").read_text(encoding="utf-8")
    checker = f"{SKILL_FOLDERS[answers['runtimes'][0]]}/docs-repository/scripts/check_repo_docs.py"
    return re.sub(r'^CHECKER=".*"$', f'CHECKER="{checker}"', source, flags=re.M)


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


# Return the planned changes to the root files: AGENTS.md, .gitignore, and the pre-commit hook.
def plan_root_files(project: Path, answers: dict, recorded: dict | None = None) -> list[tuple[str, str, str]]:
    """Returns (action, project path, new text). recorded is the AGENTS.md part of the install record."""
    plan = [plan_agents_file(project, answers, recorded or {})]
    gitignore = project / ".gitignore"
    current = gitignore.read_text(encoding="utf-8") if gitignore.exists() else ""
    new = gitignore_text(current, gitignore_block(answers))
    plan.append(("SAME" if new == current else "UPDATE" if current else "ADD", ".gitignore", new))
    if answers.get("pre_commit_hook"):
        hook = project / ".git" / "hooks" / "pre-commit"
        if not (project / ".git").is_dir():
            plan.append(("SKIP", ".git/hooks/pre-commit", "the project is not a Git repository"))
        elif hook.exists() and "docs-repository hook" not in hook.read_text(encoding="utf-8", errors="replace"):
            plan.append(("SKIP", ".git/hooks/pre-commit", "the project has its own hook; merge by hand"))
        else:
            plan.append(("ADD", ".git/hooks/pre-commit", hook_text(answers)))
    return plan


# Run build_agents.py in the project, for the selected runtimes and language skills.
def build_agents(project: Path, answers: dict, skills: list[str], catalog: dict, write: bool) -> int:
    """With --write, runs the installed copy in the project folder with project paths, so the agent files
    name no path on this computer, and the project can run the builder again later.
    Without --write, runs the framework copy as a plan."""
    if write:
        builder, source, installed = ".agents/agents/build_agents.py", ".agents/agents", SKILL_FOLDERS[answers["runtimes"][0]]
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


# Apply the plan: copy, remove, and write the files.
def apply(project: Path, files: list[tuple[str, str, Path | None]], roots: list[tuple[str, str, str]]) -> None:
    for action, relative, source in files:
        target = project / relative
        if action in ("ADD", "UPDATE"):
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        elif action == "REMOVE":
            target.unlink()
            remove_empty_folders(target.parent, project)
    for action, relative, text in roots:
        if action in ("ADD", "UPDATE", "MERGE"):
            target = project / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            if relative == ".git/hooks/pre-commit":
                target.chmod(0o755)


# Read the arguments, make the plan, print it, and apply it with --write.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--answers", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    project = args.project.resolve()
    answers_path = args.answers or project / ".agents" / "setup.json"
    if not project.is_dir() or not answers_path.is_file():
        print(f"ERROR no project folder {project}, or no answers file {answers_path}", file=sys.stderr)
        return 2
    record = json.loads(answers_path.read_text(encoding="utf-8"))
    answers, catalog = record.get("answers", {}), json.loads(CATALOG.read_text(encoding="utf-8"))
    problems = check_answers(answers, catalog)
    for problem in problems:
        print(f"ANSWER {problem}", file=sys.stderr)
    if problems:
        return 2

    # Make the plan and print each line of it.
    skills = select_skills(answers, catalog)
    recorded = record.get("installed", {}).get("files", {})
    files = plan_files(project, managed_files(answers, skills), recorded)
    roots = plan_root_files(project, answers, record.get("installed", {}).get("agents_md", {}))
    print(f"SKILLS {', '.join(skills)}")
    for action, relative, _ in files:
        if action != "SAME" and not (action == "ADD" and "/skills/" in relative):
            print(f"{action:6} {relative}")
    added = sum(1 for action, relative, _ in files if action == "ADD" and "/skills/" in relative)
    print(f"ADD    {added} skill files")
    for action, relative, text in roots:
        if action != "SAME":
            print(f"{action:6} {relative}" + (f": {text}" if action == "SKIP" else ""))
    for action, relative, _ in files:
        if action in ("KEEP", "LEFT"):
            print(f"NOTE   {relative} was changed in the project. Compare it with the framework copy by hand.")

    # Apply the plan, build the agent files, and record the install.
    if args.write:
        apply(project, files, roots)
    sys.stdout.flush()
    status = build_agents(project, answers, skills, catalog, args.write)
    if args.write:
        installed = {relative: fingerprint(project / relative) for action, relative, _ in files
                     if action in ("ADD", "UPDATE", "SAME")}
        installed.update({relative: old for action, relative, _ in files if action == "KEEP" for old in [recorded.get(relative)] if old})
        record["installed"] = {**source_version(), "date": datetime.date.today().isoformat(), "skills": skills,
                               "files": installed, "agents_md": agents_record(project, roots[0], record)}
        answers_path.parent.mkdir(parents=True, exist_ok=True)
        answers_path.write_text(json.dumps(record, indent=4) + "\n", encoding="utf-8")
    mode = "written" if args.write else "plan only; add --write to install"
    print(f"SETUP: {len(skills)} skills for {', '.join(answers['runtimes'])}; {mode}.")
    return 1 if status else 0


if __name__ == "__main__":
    sys.exit(main())
