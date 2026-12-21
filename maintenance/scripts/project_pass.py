#!/usr/bin/env python3
"""Run the checks that a project owner runs before a merge, in a local test project. Show the time of each.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use it.
Run it when the owner asks, and before a release.

Commands:
    python3 -I maintenance/scripts/project_pass.py
        Run the checks. Show one line for each action.
    python3 -I maintenance/scripts/project_pass.py --rebuild
        Build the test project again first.
    python3 -I maintenance/scripts/project_pass.py --csv
        Also add one row for each action to test-times.csv. maintenance/scripts/timing.py has the columns.
    python3 -I maintenance/scripts/project_pass.py --verbose
        Also show the full output of each action.

The test project is in maintenance/local-project/. Git ignores the folder. Do not delete it.
    base/  Built one time: a copy of maintenance/test-project/ with the framework installed, the Claude
           Code hooks and the pre-push hook on, and a Git repository with one commit on "main". The script builds it again
           only with --rebuild, or when the folder is missing.
    work/  Copied from base/ at the start of each run. A run can change or break work/.

The steps of a run:
1. Copy base/ to work/.
2. Install the current framework into work/ with setup/install.py, so that the checks use the current scripts.
3. Make a branch with a small change: one Python file and one Markdown file.
4. Run each check that a project runs before a merge, as the project's skills and AGENTS.md tell it.
   Before step 1, the script finds each tool. When one is missing, no action runs. The script names each
   missing tool and its install command, and exits 3.

Exit codes: 0 = each action finished and passed, 1 = an action failed or did not finish, 2 = setup error,
3 = a tool is missing, so no action ran.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
SEED = ROOT / "maintenance" / "test-project"
HOME = ROOT / "maintenance" / "local-project"
BASE = HOME / "base"
WORK = HOME / "work"
TIME_LIMIT = 300
TAIL_LINES = 20
PY = sys.executable
SKILLS = ".agents/skills"
GIT = ["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false",
       "-c", "core.hooksPath=/dev/null", "-c", "init.defaultBranch=main"]

# The change on the branch. The text follows the project rules, so that each check can pass.
# The Markdown file is a new file, not in docs/ and not a repository document. A change to docs/README.md or to
# README.md makes the document check read the planted gaps of the seed project (no LICENSE, no SEC document),
# so the stop gate would fail for a file that the change did not break.
CHANGE_PY = "src/tasklog/app.py"
CHANGE_MD = "NOTES.md"
PY_ADDITION = '\n\ndef count_open(tasks: list) -> int:\n    """Return the number of open tasks."""\n    return sum(1 for task in tasks if task.status == "open")\n'
MD_ADDITION = "# Notes\n\nThe app can count the open tasks.\n"


# Run one command in a folder. Stop it at the time limit.
def run(cmd: list[str], cwd: Path, stdin: str | None = None, env: dict | None = None) -> tuple[int | None, str]:
    """Return the exit code, or None at the time limit, and the output."""
    try:
        result = subprocess.run(cmd, cwd=cwd, input=stdin, capture_output=True, text=True, timeout=TIME_LIMIT,
                                env=env, check=False)
    except subprocess.TimeoutExpired:
        return None, f"stopped at the {TIME_LIMIT}-second limit"
    return result.returncode, result.stdout + result.stderr


# Build base/: the seed project, the framework, the Claude Code hooks, and one commit on "main".
def build_base() -> None:
    """Raises RuntimeError when a step fails."""
    if BASE.exists():
        shutil.rmtree(BASE)
    shutil.copytree(SEED, BASE)
    answers_path = BASE / ".agents" / "setup.json"
    record = json.loads(answers_path.read_text(encoding="utf-8"))
    record["answers"]["claude_hooks"] = True
    record["answers"]["pre_push_hook"] = True
    answers_path.write_text(json.dumps(record, indent=4) + "\n", encoding="utf-8")
    # Make the Git repository first, so that setup installs the pre-push hook.
    for cmd in ([*GIT, "init", "-q"], [PY, "-I", str(ROOT / "setup" / "install.py"), "--project", str(BASE), "--write"],
                [*GIT, "add", "-A"], [*GIT, "commit", "-q", "-m", "Base"]):
        code, output = run(cmd, BASE)
        if code != 0:
            raise RuntimeError(f"{' '.join(cmd[:4])} failed:\n{output}")


# Copy base/ to work/, and install the current framework into work/.
def reset_work() -> tuple[int | None, str]:
    if WORK.exists():
        shutil.rmtree(WORK)
    shutil.copytree(BASE, WORK, symlinks=True)
    return 0, ""


def update_framework() -> tuple[int | None, str]:
    code, output = run([PY, "-I", str(ROOT / "setup" / "install.py"), "--project", str(WORK), "--write"], WORK)
    if code != 0:
        return code, output
    for cmd in ([*GIT, "add", "-A"], [*GIT, "commit", "-q", "--allow-empty", "-m", "Current framework"]):
        code, more = run(cmd, WORK)
        output += more
        if code != 0:
            return code, output
    return 0, output


# Make the branch "change" with one Python change and one Markdown change.
def make_change() -> tuple[int | None, str]:
    code, output = run([*GIT, "switch", "-q", "-c", "change"], WORK)
    if code != 0:
        return code, output
    for name, text in ((CHANGE_PY, PY_ADDITION), (CHANGE_MD, MD_ADDITION)):
        with (WORK / name).open("a", encoding="utf-8") as handle:
            handle.write(text)
    for cmd in ([*GIT, "add", "-A"], [*GIT, "commit", "-q", "-m", "Count the open tasks"]):
        code, more = run(cmd, WORK)
        output += more
        if code != 0:
            return code, output
    return 0, output


# Run one hook of the project, as Claude Code does.
def hook(name: str) -> list[str]:
    return [PY, "-I", str(WORK / ".claude" / "hooks" / "hooks.py"), name]


def hook_env() -> dict:
    return {**os.environ, "CLAUDE_PROJECT_DIR": str(WORK)}


def hook_input(event: dict) -> str:
    return json.dumps({"cwd": str(WORK), "session_id": "project-pass", **event})


def script(skill: str, name: str) -> str:
    return f"{SKILLS}/{skill}/scripts/{name}"


# The seed project has planted gaps for the evaluation cases, such as no LICENSE and no SEC document.
# These actions must find them. Their expected exit code is 1. preflight.py reports the tools of each installed
# skill, and some of them are never installed here, so it can exit 0 or 1.
EXPECTED = {
    "check_repo_docs.py --since main": {1},
    "check_feature_docs.py docs": {1},
    "Git pre-push hook (merge_checks.py, as on git push)": {1},
    "preflight.py (session checks)": {0, 1},
}


# The actions of a run. Each action: name, command or function, standard input, environment.
def actions() -> list[tuple[str, object, str | None, dict | None]]:
    edit = lambda path: hook_input({"tool_name": "Write", "tool_input": {"file_path": path}})
    stop = hook_input({"hook_event_name": "Stop", "stop_hook_active": False})
    items: list[tuple[str, object, str | None, dict | None]] = [
        ("Copy base to work", reset_work, None, None),
        ("Install the current framework (install.py --write)", update_framework, None, None),
        ("Make the change branch", make_change, None, None),
        ("preflight.py (session checks)", [PY, "-I", script("preflight", "preflight.py"), ".", "--skills", SKILLS], None, None),
        ("check_diff.py --base main", [PY, "-I", script("code-review", "check_diff.py"), "--base", "main"], None, None),
        ("check_framework_use.py", [PY, "-I", script("code-review", "check_framework_use.py")], None, None),
        ("check_writing.py (changed Markdown)", [PY, "-I", script("asd-ste100", "check_writing.py"), CHANGE_MD], None, None),
        ("check_repo_docs.py --since main", [PY, "-I", script("docs-repository", "check_repo_docs.py"), ".", "--since", "main"], None, None),
        ("check_feature_docs.py docs", [PY, "-I", script("docs-features", "check_feature_docs.py"), "docs"], None, None),
        ("check_tasks.py docs", [PY, "-I", script("docs-tasks", "check_tasks.py"), "docs", "--root", "."], None, None),
        ("check_py_structure.py (changed Python)", [PY, "-I", script("python", "check_py_structure.py"), CHANGE_PY], None, None),
        (f"hooks.py after-edit {CHANGE_PY}", hook("after-edit"), edit(CHANGE_PY), hook_env()),
        (f"hooks.py after-edit {CHANGE_MD}", hook("after-edit"), edit(CHANGE_MD), hook_env()),
        ("hooks.py stop-gate (lint and checkers on the changed files)", hook("stop-gate"), stop, hook_env()),
        ("Git pre-push hook (merge_checks.py, as on git push)", ["sh", ".git/hooks/pre-push"], "", None),
    ]
    items.append(("Gitleaks (commits of the branch)", ["gitleaks", "git", "--redact", "--no-banner",
                  "--ignore-gitleaks-allow", "--log-opts=main..HEAD", "."], None, None))
    items.append(("Project unit tests (pytest tests/unit)", ["pytest", "-q", "-p", "no:cacheprovider", "-o", "pythonpath=src",
                  "tests/unit"], None, None))
    return items


# The programs that the actions need, and their install commands. main() checks them before any action runs.
# uv and ruff: the pre-push hook runs the Ruff lint of the Claude Code hooks on the changed Python file.
TOOLS = {"git": "brew install git", "gitleaks": "brew install gitleaks", "pytest": "pipx install pytest",
         "uv": "brew install uv", "ruff": "brew install ruff"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--rebuild", action="store_true", help="build the test project again first")
    parser.add_argument("--csv", action="store_true", help="add one row for each action to test-times.csv")
    parser.add_argument("--verbose", action="store_true", help="show the full output of each action")
    args = parser.parse_args()
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import timing

    # Find each tool first. When one is missing, run no action: the run would only fail.
    missing = [name for name in TOOLS if not shutil.which(name)]
    if missing:
        line = "=" * 72
        print(f"{line}\nSTOPPED: no action ran. {len(missing)} tool(s) are missing:")
        for name in missing:
            print(f"  MISSING DEPENDENCY {name}: {TOOLS[name]}")
        print("Agent: stop all work now. Do not look up versions, and do not try another way to run the checks.")
        print("In your next message, tell the owner each missing tool and its install command, and ask:")
        print('"Do you want to install it, or should I?"')
        print("Give the dependency report (the dependencies skill) after the owner answers, before an install.")
        print(line)
        return 3

    # Build base/ only when it is missing, or when the owner asks.
    if args.rebuild or not (BASE / ".git").is_dir():
        start = time.monotonic()
        try:
            build_base()
        except RuntimeError as error:
            print(f"SETUP ERROR {error}", file=sys.stderr)
            return 2
        print(f"BUILT  {time.monotonic() - start:6.1f}s  {BASE.relative_to(ROOT)}")
        if args.csv:
            timing.add_row("project", "Build base (one time)", "yes", "yes", time.monotonic() - start)

    failed, total = 0, 0.0
    for name, action, stdin, env in actions():
        start = time.monotonic()
        code, output = action() if callable(action) else run(action, WORK, stdin, env)
        seconds = time.monotonic() - start
        total += seconds
        finished = code is not None and "Traceback (most recent call last)" not in output
        passed = finished and code in EXPECTED.get(name, {0})
        status = "PASS" if passed else ("FAIL" if finished else "ERROR")
        if passed and code != 0:
            name = f"{name} [expected exit {code}]"
        print(f"{status:<6} {seconds:7.2f}s  {name}", flush=True)
        if args.verbose and output.strip():
            print(output.rstrip())
        elif not passed and output.strip():
            print("\n".join(output.rstrip().splitlines()[-TAIL_LINES:]))
        if args.csv:
            timing.add_row("project", name, "yes" if finished else "no", "yes" if passed else "no", seconds)
        if not passed:
            failed += 1
            if callable(action):
                print("The run stopped: a setup step failed.", file=sys.stderr)
                return 2
    print(f"Total {total:.1f}s, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
