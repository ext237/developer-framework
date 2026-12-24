#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Claude Code hooks that make the framework rules hard to skip.

Usage (Claude Code runs these commands from .claude/settings.json):
    hooks.py guard        PreToolUse for Edit, Write, MultiEdit, NotebookEdit, and Bash
    hooks.py after-edit   PostToolUse for Edit, Write, MultiEdit, and NotebookEdit
    hooks.py after-read   PostToolUse for Read and Bash
    hooks.py stop-gate    Stop and SubagentStop
    hooks.py usage-log    Stop and SubagentStop
    hooks.py missing-tool PreToolUse for each tool, PostToolUse for Bash, and UserPromptSubmit

Claude Code sends the hook input as JSON on standard input.

guard       Blocks an edit outside the project, an edit to a secrets file, an edit to the
            framework files, and an edit that the role agent does not own. Blocks an edit to an
            interface file until the agent read the project's pattern register ("read_first" in
            checks.json). Blocks "git push" in a Bash command, and the unslop-anything installer.
            Exit 2 blocks the tool call, and the reason goes to the agent.
            These limits are for the role agents. The main session works for the owner, so the guard
            never blocks it for a framework file. For a security control or a secrets file ("main" in
            checks.json), and for a push, the guard asks the owner to confirm, with the risk as the reason.
after-edit  Records each changed file for the stop gate. Then runs the formatter for the file,
            when the project has that formatter. This hook cannot undo an edit.
after-read  Records each "read_first" file that the agent read, with the Read tool or with a read
            program in a Bash command, for the guard. after-edit records a "read_first" file
            that the agent wrote, because the agent knows its content.
stop-gate   Runs the integrity check first, at the stop of the main session. The guard records the protected
            files ("integrity" in checks.json) that were changed when the session started. after-edit
            records each approved edit of a protected file. A protected file that changed in another way,
            such as by a Bash command, a script, or a hand edit, blocks the stop one time. The agent and
            the owner both get the list. A reported change is not reported again.
            Then runs the fast checks (lint and the skill checkers) on the files that the agent
            changed. A check with a "fix" command first applies its safe fixes to those files,
            and the agent gets the list of fixed files. A failure blocks the stop one time, so that the agent fixes it. When the
            checks fail again, the agent can stop, and the result is "needs-review".
            When a program that a check needs is missing, no check runs, and the gate blocks the
            stop one time: the agent must stop its work and ask the owner to install the program.
            A missing project file, such as a config file, makes only that check NOT RUN.
missing-tool
            Stops all work when a tool is missing. After a Bash command, also a failed command, it finds
            a MISSING DEPENDENCY line and a stop line of a check in the output, and records the stop for
            the session. The stop gate records it too.
            Then it blocks each tool call, except AskUserQuestion, until the owner sends a message.
            So the agent tells the owner at once, and does no research and no other work before.
            It does not read the output of a command that shows a project file, such as "cat" of a
            document that quotes the message.
usage-log   Adds the token use of the session or the agent run to .claude/hooks/state/usage.jsonl,
            in the main working folder of the repository. Each line is a total up to that stop:
            the agent, its tier, the task ID from its first message, the tokens of each model,
            "start" (the date and time of the first transcript line, in UTC), and "duration_ms"
            (the milliseconds from the first to the last transcript line). The line has no prompt text. The team-workflow skill's scripts/usage_report.py reads
            the file. This hook never blocks.

The rules for each role, and the checks for each skill, are in checks.json next to this file.
A project can set its own test folders in .agents/hooks.json. See framework-docs/working-with-agents.md.

The hooks find measurable problems only. They do not stop each file change that a Bash command
can make, and they do not read the scripts that a command runs. Keep the review and the CI checks.
The guard blocks the tool call when it cannot read the hook input or when it fails.

Uses only the Python standard library. Run with Python 3.10 or later.
Exit codes: 0 = allow, 2 = block. Other codes are errors that do not block.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
CHECKS_FILE = HERE / "checks.json"
STATE = ".claude/hooks/state"
USAGE_LOG = "usage.jsonl"
MISSING_FILE = "missing-tool.json"
# The tools that the missing-tool stop allows. The agent can ask the owner with them.
ASK_TOOLS = ("AskUserQuestion",)
# A line that a check or a test writes when a tool is missing. A line from "grep" starts with a file name, so it does not match.
MISSING_LINE = re.compile(r"^[ \t]*(?:AssertionError: |PRE-PUSH BLOCKED: |FAILED \S+ - AssertionError: )?MISSING DEPENDENCY\b.*$",
                          re.MULTILINE)
# A stop line that a check or a test writes with each MISSING DEPENDENCY line. Without one, the line is only text,
# such as a document in the output of "git log -p".
STOP_LINE = re.compile(r"STOPPED: |PRE-PUSH BLOCKED: MISSING DEPENDENCY|The test did not run")
MISSING_TOOL_STOP = ("STOPPED: a tool is missing. Stop all work now. Do not look up versions or advisories, do not install,"
                     " and do not try another way to run the test. In your next message, tell the owner each missing tool,"
                     " the test that needs it, and the install command. Ask: \"Do you want to install it, or should I?\""
                     " Each tool call is blocked until the owner answers. Give the dependency report from the dependencies"
                     " skill only after the owner answers, before an install.")
MODELS_FILE = ".agents/agents/models.json"
PATTERNS_FILE = "docs/project/patterns.md"
TASK_ID = re.compile(r"\b[A-Z][A-Z0-9]*-\d{3}-T\d{2,}\b")
TIER_SUFFIX = re.compile(r"-(t\d+)$")
PROJECT_RULES = ".agents/hooks.json"
SKILL_FOLDERS = (".agents/skills", ".claude/skills")
EDIT_TOOLS = ("Edit", "Write", "MultiEdit", "NotebookEdit")
BASELINE_FILE = "integrity-baseline.json"
APPROVED_FILE = "integrity-approved.tsv"
READ_PROGRAMS = ("cat", "head", "tail", "less", "more", "sed", "awk", "grep", "egrep", "rg", "bat", "nl")
# The read programs whose first operand is a pattern or a script, not a file.
SCRIPT_PROGRAMS = ("grep", "egrep", "rg", "sed", "awk")
# The options that give the pattern or the script. When one is present, the first operand is a file.
SCRIPT_OPTIONS = ("-e", "-f", "--regexp", "--file", "--expression")
# The options of each program that take the next word as their value.
OPTION_VALUES = {
    "grep": ("-e", "-f", "-m", "-A", "-B", "-C", "--regexp", "--file"),
    "egrep": ("-e", "-f", "-m", "-A", "-B", "-C", "--regexp", "--file"),
    "rg": ("-e", "-f", "-m", "-A", "-B", "-C", "-g", "-t", "-T", "--regexp", "--file", "--glob", "--type"),
    "sed": ("-e", "-f", "-l", "--expression", "--file"),
    "awk": ("-f", "-v", "-F", "-i", "--file", "--include"),
    "sudo": ("-u", "-g", "-C", "-h", "-p", "-U", "-r", "-t", "-D"),
    "doas": ("-u", "-C"),
    "env": ("-u", "-C", "--unset", "--chdir"),
    "nice": ("-n",),
    "timeout": ("-s", "-k", "--signal", "--kill-after"),
    "xargs": ("-n", "-P", "-L", "-s", "-I", "-d", "-E", "-a"),
}
OUTPUT_LINES = 40
# The words that start another command, such as "sudo git push". The guard looks past them.
PREFIX_WORDS = ("env", "sudo", "doas", "command", "builtin", "exec", "time", "nice", "nohup", "xargs", "stdbuf",
                "timeout", "then", "do", "else", "elif", "if", "while", "until", "{", "}", "!", "(", ")")
SHELLS = ("sh", "bash", "zsh", "dash", "ksh", "fish")
# The folders below ~/.claude that an agent can write: the memory of each project, and the plan files.
CLAUDE_HOME_WRITES = (re.compile(r"projects/[^/]+/memory(?:/.*)?\Z"), re.compile(r"plans(?:/.*)?\Z"))
# The time limit for all the checks of one stop. The hook time limit in the settings template is 300 seconds.
STOP_BUDGET = 240

# Stop check commands from installing or syncing packages as a side effect. The preflight script does the same.
SAFE_ENV = {"npm_config_yes": "false", "UV_NO_SYNC": "1", "NO_COLOR": "1", "FORCE_COLOR": "0"}
# Color and cursor codes hide the error lines from a model. run() removes the codes that a tool sends anyway.
TERMINAL_CODE = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|\x1b\][^\x07]*\x07")


# Return the project root folder, with each link resolved.
def project_root(event: dict) -> Path:
    """Claude Code sets CLAUDE_PROJECT_DIR. The folder of the session is the fallback."""
    return Path(os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or "."))


# Return the role of the agent that sent the event. A tier copy, such as reviewer-t3, has the rules of its role.
def event_role(event: dict) -> str:
    """build_agents.py names a tier copy <role>-t<N>. Without this, a copy gets no role limits."""
    return re.sub(r"-t\d+$", "", event.get("agent_type") or "main")


# Read checks.json, and add the project's own test folders from .agents/hooks.json.
def load_rules(project: Path) -> dict:
    rules = json.loads(CHECKS_FILE.read_text(encoding="utf-8"))
    local = project / PROJECT_RULES
    if local.is_file():
        try:
            override = json.loads(local.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            override = {}
        for key in ("qa_tests", "security_tests", "developer_tests", "ui_files"):
            if isinstance(override.get(key), list):
                rules["paths"][key] = override[key]
    return rules


# Change a glob pattern into a regular expression. "**" matches folders, "*" and "?" do not match "/".
def glob_regex(pattern: str, ignore_case: bool = False) -> re.Pattern:
    parts, index = [], 0
    while index < len(pattern):
        if pattern.startswith("**/", index):
            parts.append("(?:.*/)?")
            index += 3
        elif pattern.startswith("**", index):
            parts.append(".*")
            index += 2
        elif pattern[index] == "*":
            parts.append("[^/]*")
            index += 1
        elif pattern[index] == "?":
            parts.append("[^/]")
            index += 1
        else:
            parts.append(re.escape(pattern[index]))
            index += 1
    return re.compile("".join(parts) + r"\Z", re.IGNORECASE if ignore_case else 0)


# Return True when the path matches one of the patterns. A pattern with no "/" matches the file name at each depth.
def matches(relative: str, patterns: list[str], ignore_case: bool = False) -> bool:
    """Use ignore_case for a block rule. On macOS and Windows, ".ENV" and ".env" are the same file."""
    for pattern in patterns:
        target = relative if "/" in pattern else relative.rsplit("/", 1)[-1]
        if glob_regex(pattern, ignore_case).match(target):
            return True
    return False


# Expand the names of path groups, such as "@qa_tests", into their patterns.
def expand(patterns: list[str], groups: dict) -> list[str]:
    result = []
    for pattern in patterns:
        result += groups.get(pattern[1:], []) if pattern.startswith("@") else [pattern]
    return result


# Return the folders of the Git worktrees that the project registered, such as "git worktree add ../task-x".
def worktree_roots(project: Path) -> list[Path]:
    """Agents work in a worktree for parallel tasks, and a worktree is often a sibling folder of the project.
    Git writes one folder for each worktree in .git/worktrees. Its "gitdir" file names the .git file of the worktree."""
    roots = []
    try:
        entries = list((project / ".git" / "worktrees").iterdir())
    except OSError:
        return roots
    for entry in entries:
        try:
            roots.append(Path(os.path.realpath(Path((entry / "gitdir").read_text(encoding="utf-8").strip()).parent)))
        except OSError:
            continue
    return roots


# Return the path of a file in the project or in one of its worktrees, with each link resolved.
# Return None for a path outside both. The path is relative to the folder that holds it.
def project_path(project: Path, path: str, cwd: str) -> str | None:
    full = Path(os.path.realpath(Path(cwd or project, path)))
    for root in [*worktree_roots(project), project]:
        try:
            return full.relative_to(root).as_posix()
        except ValueError:
            continue
    return None


# Return the folder that holds the file: a worktree of the project, or the project. The guard reads the file there.
def holding_root(project: Path, path: str, cwd: str) -> Path:
    full = Path(os.path.realpath(Path(cwd or project, path)))
    for root in [*worktree_roots(project), project]:
        if full.is_relative_to(root):
            return root
    return project


# Return True when an edit outside the project goes to a folder that Claude Code uses for its own work.
def allowed_outside(path: str, event: dict) -> bool:
    """Below ~/.claude, only the memory folders and the plan files. The settings, hooks, agents, and skills
    there apply to each project, so an agent must not change them."""
    full = Path(os.path.realpath(path))
    scratchpad = event.get("scratchpad_dir")
    if isinstance(scratchpad, str) and scratchpad and full.is_relative_to(os.path.realpath(scratchpad)):
        return True
    home = Path(os.path.realpath(os.path.expanduser("~/.claude")))
    if not full.is_relative_to(home):
        return False
    return any(pattern.match(full.relative_to(home).as_posix()) for pattern in CLAUDE_HOME_WRITES)


# Return the reason to block one file edit, or "" to allow it.
def edit_problem(relative: str, role: str, rules: dict) -> str:
    """Each role can edit the paths in its "allow" list only, when the role has one. The paths in its "deny" list
    are always blocked, except the paths in its "deny_except" list. The "all" entry applies to each role,
    the main session too."""
    if relative.casefold() == MODELS_FILE and role != "main":
        return "Send the requested models.json change to the coordinator. The coordinator makes it when the owner asks."
    groups, roles = rules["paths"], rules["roles"]
    for name in ("all", role):
        # The main session is not limited by the "all" entry. The owner directs it. See owner_warning().
        if name == "all" and role == "main":
            continue
        entry = roles.get(name, {})
        if matches(relative, expand(entry.get("deny", []), groups), ignore_case=name in ("all", "main")) and \
                not matches(relative, expand(entry.get("deny_except", []), groups)):
            return entry.get("deny_reason", "This file is not yours to edit.")
    entry = roles.get(role, {})
    if "allow" in entry and not matches(relative, expand(entry["allow"], groups)):
        return entry.get("allow_reason", "This role cannot edit this file.")
    return ""


# Return the words of the command in one segment, after the variable settings and the prefix words.
def command_words(words: list[str]) -> list[str]:
    """Examples: "A=1 git push", "sudo -u x git push", "timeout 10 git push", "if true; then git push; fi"."""
    while words:
        first = os.path.basename(words[0])
        if "=" in words[0] and not words[0].startswith("-"):
            words = words[1:]
        elif first in PREFIX_WORDS:
            words = words[1:]
            while words and (words[0].startswith("-") or first == "timeout" and re.fullmatch(r"[\d.]+[smhd]?", words[0])):
                words = words[2:] if words[0] in OPTION_VALUES.get(first, ()) else words[1:]
        else:
            break
    return words


# Return the commands that a Bash command runs inside other text: "bash -c", "eval", "$(...)", and backquotes.
def inner_commands(words: list[str]) -> list[str]:
    text = " ".join(words)
    inner = re.findall(r"\$\((.*)\)", text, re.S) + re.findall(r"`([^`]*)`", text)
    program = os.path.basename(words[0]) if words else ""
    if program == "eval":
        inner.append(" ".join(words[1:]))
    if program in SHELLS:
        for index, word in enumerate(words[1:-1], start=1):
            if re.fullmatch(r"-[a-z]*c[a-z]*", word) or word == "<<<":
                inner.append(words[index + 1])
                break
    if program == "find":
        for index, word in enumerate(words):
            if word in ("-exec", "-execdir", "-ok", "-okdir"):
                rest = words[index + 1:]
                inner.append(" ".join(rest[:next((n for n, w in enumerate(rest) if w in (";", "+")), len(rest))]))
    return inner


# Return True when a Bash command has a "git push", also with options before "push", such as "git -C . push".
def has_git_push(command: str, depth: int = 0) -> bool:
    """Also finds a push after a prefix word, such as "sudo" or "env", inside "bash -c", "eval", or "$(...)",
    and through a git alias, such as "git -c alias.p=push p". A command that the guard cannot read, or that
    sends text to a shell on standard input, is a push when it has the words "git" and "push"."""
    segments = command_segments(command, groups=True)
    loose = bool(re.search(r"\bgit\b.*\bpush\b", command, re.S))
    if not segments and command.strip():
        return loose
    for words in segments:
        if depth < 5 and any(has_git_push(inner, depth + 1) for inner in inner_commands(words)):
            return True
        words = command_words(words)
        if not words:
            continue
        reads_input = all(word.startswith("-") for word in words[1:])
        if os.path.basename(words[0]) in SHELLS and reads_input and loose or is_git_push(words):
            return True
    return False


# Return True when the words of one command are a git push, also with options before "push", or through an alias.
def is_git_push(words: list[str]) -> bool:
    if os.path.basename(words[0]) != "git":
        return False
    index = 1
    while index < len(words) and words[index].startswith("-"):
        value = words[index][2:] if words[index].startswith("-c") and len(words[index]) > 2 else \
            words[index + 1] if words[index] == "-c" and index + 1 < len(words) else ""
        if re.match(r"alias\..*\bpush\b", value):
            return True
        index += 2 if words[index] in ("-C", "-c", "--git-dir", "--work-tree", "--namespace") else 1
    return index < len(words) and words[index] == "push"


# Return True when the words of one command merge, release, publish, or deploy.
def is_publish(words: list[str]) -> bool:
    """Examples: "gh pr merge 5", "gh -R a/b release create v1", "npm publish", "vercel --prod", "npx vercel", "netlify deploy"."""
    program = os.path.basename(words[0])
    rest = [word for word in words[1:] if not word.startswith("-")]
    pairs = [rest[index:index + 2] for index in range(len(rest))]
    if program == "gh":
        return ["pr", "merge"] in pairs or ["release", "create"] in pairs
    if program in ("npm", "pnpm", "yarn", "bun"):
        return rest[:1] == ["publish"]
    if program == "vercel":
        return True
    if program == "netlify":
        return rest[:1] == ["deploy"]
    if program in ("npx", "pnpx", "bunx") and rest:
        return os.path.basename(rest[0]) == "vercel" or (os.path.basename(rest[0]) == "netlify" and rest[1:2] == ["deploy"])
    return False


# Return True when a Bash command merges, releases, publishes, or deploys, also inside "bash -c", "eval", or "$(...)".
def has_publish_command(command: str, depth: int = 0) -> bool:
    segments = command_segments(command, groups=True)
    if not segments and command.strip():
        return bool(re.search(r"\bgh\b.*\b(pr\s+merge|release\s+create)\b|\b(npm|pnpm|yarn|bun)\s+publish\b|\bvercel\b|\bnetlify\s+deploy\b",
                              command, re.S))
    for words in segments:
        if depth < 5 and any(has_publish_command(inner, depth + 1) for inner in inner_commands(words)):
            return True
        words = command_words(words)
        if words and is_publish(words):
            return True
    return False


# Return True when a Bash command runs the unslop-anything installer. Only its "detect" command is allowed.
def runs_detector_installer(command: str) -> bool:
    """Without "detect", the package copies its own skill into the agent folders and deletes older copies there.
    A package install, such as "npm install unslop-anything", is allowed. The name in a message or in a
    search, such as "rg unslop-anything", is not a run."""
    segments = command_segments(command, groups=True)
    if not segments and command.strip():
        return bool(re.search(r"\bunslop-anything\b(?!\s+detect\b)", command))
    for words in segments:
        words = command_words(words)
        names = [index for index, word in enumerate(words) if re.fullmatch(r"unslop-anything(?:@[\w.^~-]+)?", os.path.basename(word))]
        if not names:
            continue
        program, index = os.path.basename(words[0]), names[0]
        if program in ("npm", "pnpm", "yarn", "bun") and any(word in ("install", "add", "i") for word in words[1:index]):
            continue
        if index == 0 or program in ("npx", "pnpx", "bunx", "npm", "pnpm", "yarn", "bun"):
            if words[index + 1:index + 2] != ["detect"]:
                return True
    return False


def settings_hooks(text: str) -> str:
    """Read settings with unique keys. Return the "hooks" part as text, so that two settings can be compared."""
    def unique_keys(pairs: list[tuple]) -> dict:
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate settings key")
            result[key] = value
        return result

    settings = json.loads(text, object_pairs_hook=unique_keys)
    if not isinstance(settings, dict):
        raise ValueError("Expected a settings object")
    return json.dumps(settings.get("hooks"), sort_keys=True)


def settings_keep_hooks(path: Path, tool: str, data: dict) -> bool:
    """Check the complete result of a Write, Edit, or MultiEdit. A change to the permissions, the model, or
    any other setting is free. A change to the "hooks" part is not, because it can turn the hooks off."""
    try:
        before = path.read_text(encoding="utf-8") if path.exists() else "{}"
        if tool == "Write":
            after = data["content"]
        elif tool in ("Edit", "MultiEdit") and path.is_file():
            edits = [data] if tool == "Edit" else data["edits"]
            if not isinstance(edits, list) or not edits:
                return False
            after = before
            for edit in edits:
                old = edit["old_string"]
                if not old or old not in after:
                    return False
                if not edit.get("replace_all") and after.count(old) != 1:
                    return False
                after = after.replace(old, edit["new_string"])
        else:
            return False
        return settings_hooks(before) == settings_hooks(after)
    except (OSError, ValueError, KeyError, TypeError):
        return False


# Return the rows of the tables in a text that have the status "Accepted". A row is its cells, joined by " | ".
def accepted_rows(text: str) -> set[str]:
    rows = set()
    for line in text.splitlines():
        if line.lstrip().startswith("|"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if "Accepted" in cells:
                rows.add(" | ".join(cells))
    return rows


# Return the reason to block a role agent's edit of an Accepted row in the pattern register, or "" to allow it.
def accepted_problem(project: Path, relative: str, role: str, tool: str, data: dict) -> str:
    """Only the owner accepts a design choice, and only the main session writes it. A role agent adds and changes
    other rows (Default, Found, Provisional, Conflict). It cannot add, change, or remove an Accepted row."""
    if role == "main" or relative != PATTERNS_FILE or tool not in ("Write", "Edit", "MultiEdit"):
        return ""
    path = project / relative
    try:
        before = path.read_text(encoding="utf-8") if path.is_file() else ""
        if tool == "Write":
            after = data["content"]
        else:
            edits = [data] if tool == "Edit" else data["edits"]
            after = before
            for edit in edits:
                if edit["old_string"] not in after:
                    return ""
                after = after.replace(edit["old_string"], edit["new_string"], 1 if not edit.get("replace_all") else -1)
    except (OSError, KeyError, TypeError):
        return ""
    if accepted_rows(before) != accepted_rows(after):
        return ("Only the owner accepts a design choice, and only the coordinator writes it. You cannot add, change, or remove "
                "a row with the status Accepted. Use Found, Provisional, or Conflict. Tell the coordinator when an Accepted row is wrong.")
    return ""


# Return True when the first **Status:** line of a text is Approved or Done.
def approved_status(text: str) -> bool:
    status = re.search(r"^\*\*Status:\*\*\s*(\w+)", text, re.MULTILINE)
    return bool(status) and status.group(1) in ("Approved", "Done")


# Return the text of the file after a Write, Edit, or MultiEdit, or "" when the result is not known.
def proposed_text(before: str, tool: str, data: dict) -> str:
    try:
        if tool == "Write":
            return data["content"]
        if tool not in ("Edit", "MultiEdit"):
            return ""
        after = before
        for edit in [data] if tool == "Edit" else data["edits"]:
            if edit["old_string"] not in after:
                return ""
            after = after.replace(edit["old_string"], edit["new_string"], -1 if edit.get("replace_all") else 1)
        return after
    except (KeyError, TypeError):
        return ""


# Return True when the file is in the "approved_docs" paths, and it is Approved or Done before or after the edit.
def approved_document(project: Path, relative: str, rules: dict, tool: str = "", data: dict | None = None) -> bool:
    """An Approved spec, task map, design, or UX document is the authority during the build. Only the owner
    approves one. So an edit that sets the status to Approved or Done, or a new file that is already Approved, also counts."""
    entry = rules.get("approved_docs", {})
    if not matches(relative, expand(entry.get("paths", []), rules["paths"]), ignore_case=True):
        return False

    # The file as it is now. A new file has no text.
    path = project / relative
    try:
        before = path.read_text(encoding="utf-8") if path.is_file() else ""
    except (OSError, UnicodeDecodeError):
        before = ""

    # The file as the edit leaves it.
    return approved_status(before) or approved_status(proposed_text(before, tool, data or {}))


# Return the reason to warn the owner before the main session edits this file, or "" for no warning.
def owner_warning(relative: str, rules: dict) -> str:
    """The main session works for the owner, so the guard never blocks it. For a security control or a
    secrets file, the guard asks the owner to confirm, with the risk as the reason. For an agent, skill, or
    hook file, the owner confirms that the owner asked for the change. That prompt is the one approval."""
    groups = rules["paths"]
    for entry in rules["roles"].get("main", {}).get("ask", []):
        if matches(relative, expand(entry.get("paths", []), groups), ignore_case=True) and \
                not matches(relative, expand(entry.get("except", []), groups)):
            return entry.get("reason", "Confirm this change with the owner.")
    return ""


# Send the owner a confirmation request with the reason, and let the owner decide. This is not a block.
def ask(reason: str) -> int:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask",
                                              "permissionDecisionReason": reason}}))
    return 0


# Return the state file of the session with this name, for the integrity check.
def session_file(project: Path, event: dict, name: str) -> Path:
    return changes_file(project, event).parent / name


# Return each protected file that differs from the Git HEAD, with a hash of its content. A deleted file has "deleted".
def protected_changes(project: Path, rules: dict) -> dict[str, str]:
    """A folder that is not a Git repository has no changes. The hook state folder is not a protected file."""
    patterns = expand(rules.get("integrity", {}).get("paths", []), rules["paths"])
    if not patterns:
        return {}
    try:
        output = subprocess.run(["git", "status", "--porcelain", "-z", "--untracked-files=all"], cwd=project,
                                capture_output=True, text=True, timeout=10, check=True).stdout
    except (OSError, subprocess.SubprocessError):
        return {}
    entries, changes, index = output.split("\0"), {}, 0
    while index < len(entries):
        entry = entries[index]
        index += 1
        if len(entry) < 4:
            continue
        status, relative = entry[:2], entry[3:]

        # A rename or a copy has a second entry: the old path.
        if "R" in status or "C" in status:
            index += 1
        if relative.startswith(STATE + "/") or not matches(relative, patterns, ignore_case=True):
            continue
        path = project / relative
        changes[relative] = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "deleted"
    return changes


# Record the protected files that were changed when the session started. Do this one time for each session.
def record_baseline(project: Path, event: dict) -> None:
    """The guard runs before the first tool call, so the baseline shows the state before the agent did work."""
    baseline = session_file(project, event, BASELINE_FILE)
    if baseline.exists():
        return
    try:
        changes = protected_changes(project, load_rules(project))
        baseline.parent.mkdir(parents=True, exist_ok=True)
        baseline.write_text(json.dumps(changes, indent=2) + "\n", encoding="utf-8")
    except OSError:
        return


# Record the content of a protected file after an approved edit, or after a reported change.
def record_approved(project: Path, event: dict, relative: str, digest: str) -> None:
    record = session_file(project, event, APPROVED_FILE)
    record.parent.mkdir(parents=True, exist_ok=True)
    with record.open("a", encoding="utf-8") as handle:
        handle.write(f"{digest}\t{relative}\n")


# Return the protected files that changed without an approved edit in this session.
def unapproved_changes(project: Path, event: dict, rules: dict) -> dict[str, str]:
    baseline_path = session_file(project, event, BASELINE_FILE)
    if not baseline_path.is_file():
        return {}
    try:
        baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        baseline = {}
    approved = set()
    record = session_file(project, event, APPROVED_FILE)
    if record.is_file():
        approved = {tuple(line.split("\t", 1)) for line in record.read_text(encoding="utf-8").splitlines() if "\t" in line}
    return {relative: digest for relative, digest in protected_changes(project, rules).items()
            if baseline.get(relative) != digest and (digest, relative) not in approved}


# Block the stop one time when a protected file changed without an approved edit. Tell the agent and the owner.
def integrity_check(project: Path, event: dict, rules: dict) -> int | None:
    """Return None when each change is approved. A reported change is recorded, so that it is not reported again.
    So the block happens one time, and the next stop runs the fast checks."""
    changes = unapproved_changes(project, event, rules)
    if not changes:
        return None
    for relative, digest in changes.items():
        record_approved(project, event, relative, digest)
    files = ", ".join(sorted(changes))
    owner = (f"Integrity check: these protected files changed without an approved edit: {files}. "
             "A Bash command, a script, another tool, or a hand edit made the change. Look at it with git diff.")
    agent = (f"Integrity check: these agent, skill, hook, or test files changed without an approved edit: {files}. "
             "Tell the owner each file, what changed, and why. Do not undo or redo the change to clear this check. "
             "The owner decides.")
    print(json.dumps({"systemMessage": owner, "decision": "block", "reason": agent}))
    return 0


# The PreToolUse hook: block a file edit or a command that breaks a rule.
def guard(event: dict) -> int:
    project, role = project_root(event), event_role(event)
    tool, data = event.get("tool_name", ""), event.get("tool_input") or {}
    record_baseline(project, event)
    if tool == "Bash":
        if has_git_push(str(data.get("command", ""))):
            if role == "main":
                return ask("This command pushes to a remote. Push only because the owner asked for it.")
            return block("Role agents do not push. Tell the coordinator that the branch is ready to push.")
        if has_publish_command(str(data.get("command", ""))):
            if role == "main":
                return ask("This command merges, releases, publishes, or deploys. Do it only because the owner asked for it.")
            return block("Role agents do not merge, release, publish, or deploy. Tell the coordinator. "
                         "Do not wait for a permission prompt: nobody can answer it in a run.")
        if runs_detector_installer(str(data.get("command", ""))):
            reason = ("Run unslop-anything only with its detect command. Without it, the package installs its own skill "
                      "into the agent folders. See the ui-design skill's references/detector.md.")
            return ask(reason) if role == "main" else block(reason)
        return 0
    if tool not in EDIT_TOOLS:
        return 0
    path = data.get("file_path") or data.get("notebook_path")
    if not path:
        return 0
    relative = project_path(project, path, event.get("cwd", ""))
    if relative is None:
        if allowed_outside(path, event):
            return 0
        return block(f"{path} is outside the project folder. Work only in {project}.")
    rules = load_rules(project)

    # Read the file in the folder that holds it. In a worktree, the main copy can have a different status.
    root = holding_root(project, path, event.get("cwd", ""))
    problem = edit_problem(relative, role, rules) or read_first_problem(project, relative, event, rules) \
        or accepted_problem(root, relative, role, tool, data)
    approved = approved_document(root, relative, rules, tool, data)
    if not problem and approved and role != "main":
        problem = rules["approved_docs"].get("agent_reason", "This document is Approved. Hand back a Question to the coordinator.")
    if not problem and relative.casefold() in (".claude/settings.local.json", ".claude/settings.json"):
        if role != "main":
            problem = "Send the requested settings change to the coordinator. The coordinator makes it when the owner asks."
        elif not settings_keep_hooks(root / relative, tool, data):
            return ask("This edit changes the hooks in the settings. The hooks keep the role agents inside their limits. Confirm that the owner asked for it.")
    if problem:
        return block(f"Blocked: {relative} ({role}). {problem}")
    warning = owner_warning(relative, rules) if role == "main" else ""
    if not warning and approved:
        warning = rules["approved_docs"].get("main_reason", "This document is Approved. Confirm only if you approved this change.")
    return ask(f"{relative}: {warning}") if warning else 0


# Return the reason to block an edit until the agent reads a file, or "" to allow it.
def read_first_problem(project: Path, relative: str, event: dict, rules: dict) -> str:
    """A "read_first" rule applies only when the project has the file to read. An edit to that file is always allowed.
    Test files and records are not interface code, so the "except" groups are always allowed."""
    done = recorded_reads(project, event)
    groups = rules["paths"]
    for rule in rules.get("read_first", []):
        source = rule.get("read", "")
        if not source or relative == source or source in done or not (project / source).is_file():
            continue
        if matches(relative, expand(rule.get("except", []), groups)):
            continue
        if matches(relative, expand(rule.get("files", []), groups)):
            return rule.get("reason", f"Read {source} first.")
    return ""


# Send the reason to the agent, and block the tool call or the stop.
def block(reason: str) -> int:
    print(reason, file=sys.stderr)
    return 2


# Return the state file that lists the files that one agent changed in one session.
def changes_file(project: Path, event: dict) -> Path:
    session = re.sub(r"[^A-Za-z0-9_-]", "_", event.get("session_id") or "session")
    agent = re.sub(r"[^A-Za-z0-9_-]", "_", event.get("agent_id") or "main")
    return project / STATE / session / f"{agent}.txt"


# Return the state file that lists the "read_first" files that one agent read in one session.
def reads_file(project: Path, event: dict) -> Path:
    """The suffix is not ".txt", so that the stop gate does not read it as a list of changed files."""
    return changes_file(project, event).with_suffix(".reads")


# Return the "read_first" files that the agent read in this session.
def recorded_reads(project: Path, event: dict) -> set[str]:
    record = reads_file(project, event)
    return set(record.read_text(encoding="utf-8").split("\n")) - {""} if record.is_file() else set()


# Record "read_first" files in the reads file of the agent.
def record_reads(project: Path, event: dict, found: list[str]) -> None:
    if found:
        record = reads_file(project, event)
        record.parent.mkdir(parents=True, exist_ok=True)
        with record.open("a", encoding="utf-8") as handle:
            handle.write("".join(source + "\n" for source in found))


# Return the words of each command in a Bash command line. Split only on operators outside quotes.
def command_segments(command: str, groups: bool = False) -> list[list[str]]:
    """Splits on "&&", "||", ";", "|", "&", and a new line. A "|" inside quotes stays in its word.
    With groups, also splits on "(" and ")" outside quotes. A line with a quote that does not close gives no segments."""
    # Remove each copy of one output to another, such as "2>&1". Make "&>" and ">&" a plain redirect, so that
    # the "&" does not split the command.
    command = re.sub(r"\d*>&(\d+|-)", " ", command)
    command = re.sub(r"&>|>&", ">", command)
    operators = ";&|()" if groups else ";&|"
    lexer = shlex.shlex(command.replace("\n", " ; "), posix=True, punctuation_chars=operators)
    lexer.whitespace_split = True
    segments: list[list[str]] = [[]]
    try:
        for word in lexer:
            if word and set(word) <= set(operators):
                segments.append([])
            else:
                segments[-1].append(word)
    except ValueError:
        return []
    return [words for words in segments if words]


# Return True when a "sed" or "awk" command changes its files in place. An in-place edit is not a read.
def edits_in_place(program: str, words: list[str]) -> bool:
    """sed: -i, -I (BSD), -i.bak, a short option group with i, and --in-place or a short form of it, such as --in.
    awk: -i inplace, as gawk uses it."""
    if program == "awk":
        return any(word == "-i" and following in ("inplace", "inplace.awk") or word.startswith("--include=inplace")
                   for word, following in zip(words, words[1:] + [""]))
    for word in words[1:]:
        option = word.split("=")[0]
        if word.startswith("--") and len(option) >= 3 and "--in-place".startswith(option):
            return True
        if word.startswith("-") and not word.startswith("--") and ("i" in word[1:] or "I" in word[1:]):
            return True
    return False


# Return the file operands of one read program. Skip the options, the redirect targets, and the script.
def read_operands(program: str, words: list[str]) -> list[str]:
    """For grep, rg, sed, and awk, the first operand is the pattern or the script, unless an option such as
    "-e" gives it."""
    takes_value = OPTION_VALUES.get(program, ())
    operands, skip_next, script_given = [], False, False
    for word in words:
        if skip_next:
            skip_next = False
        elif word in (">", ">>", "<", "<<", "2>"):
            skip_next = True
        elif word in takes_value:
            skip_next = True
            script_given = script_given or word in SCRIPT_OPTIONS
        elif not word.startswith(("-", ">", "<", "2>")):
            operands.append(word)
    if program in SCRIPT_PROGRAMS and operands and not script_given:
        operands = operands[1:]
    return operands


# Return the project files that a Bash command reads with a read program, such as "cat" or "grep".
def files_read_by_command(project: Path, command: str, cwd: str) -> set[str]:
    """Follows "cd" in the same command. "sed -i" and "awk -i inplace" change the file, so they are not reads."""
    found: set[str] = set()
    folder = cwd or str(project)
    for words in command_segments(command):
        while words and "=" in words[0] and not words[0].startswith("-"):
            words = words[1:]
        if not words:
            continue
        program = os.path.basename(words[0])
        if program == "cd" and len(words) > 1:
            folder = os.path.join(folder, os.path.expanduser(words[1]))
        elif program in READ_PROGRAMS and not (program in ("sed", "awk") and edits_in_place(program, words)):
            paths = (project_path(project, operand, folder) for operand in read_operands(program, words[1:]))
            found.update(path for path in paths if path is not None)
    return found


# The PostToolUse hook for Read and Bash: record each "read_first" file that the agent read.
def after_read(event: dict) -> int:
    """A Bash command counts as a read only when a read program, such as "cat", opens the file. This hook never blocks."""
    project = project_root(event)
    data = event.get("tool_input") or {}
    sources = [rule.get("read", "") for rule in load_rules(project).get("read_first", [])]
    if event.get("tool_name") == "Read":
        path = data.get("file_path")
        relative = project_path(project, path, event.get("cwd", "")) if path else None
        found = [source for source in sources if source and source == relative]
    else:
        read = files_read_by_command(project, str(data.get("command", "")), event.get("cwd", ""))
        found = [source for source in sources if source and source in read]
    record_reads(project, event, found)
    return 0


# Return the state file that records a missing tool. One file for each session, so that each agent of the session stops.
def missing_file(project: Path, event: dict) -> Path:
    return changes_file(project, event).parent / MISSING_FILE


# Record the MISSING DEPENDENCY lines, so that the missing-tool stop blocks the next tool calls.
def record_missing(project: Path, event: dict, lines: list[str]) -> None:
    record = missing_file(project, event)
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "lines": lines[:20]}, indent=2) + "\n",
                      encoding="utf-8")


# Return the text output of a tool call. Claude Code gives a Bash result as an object with stdout and stderr.
def response_text(response: object) -> str:
    if isinstance(response, str):
        return response
    if isinstance(response, dict):
        return "\n".join(str(response.get(key) or "") for key in ("stdout", "stderr", "output"))
    return json.dumps(response) if response is not None else ""


# The missing-tool hook: stop all work at a missing tool, until the owner answers.
def missing_tool(event: dict) -> int:
    """PostToolUse and PostToolUseFailure find the stop, PreToolUse blocks, and UserPromptSubmit clears the stop."""
    project = project_root(event)
    record = missing_file(project, event)
    name = event.get("hook_event_name", "")
    if name == "UserPromptSubmit":
        record.unlink(missing_ok=True)
        return 0
    if name == "PreToolUse":
        if not record.is_file() or event.get("tool_name") in ASK_TOOLS:
            return 0
        try:
            lines = json.loads(record.read_text(encoding="utf-8")).get("lines", [])
        except (OSError, json.JSONDecodeError, AttributeError):
            lines = []
        return block("\n".join([MISSING_TOOL_STOP, *lines]))
    if name not in ("PostToolUse", "PostToolUseFailure") or event.get("tool_name") != "Bash":
        return 0
    data = event.get("tool_input") or {}
    if files_read_by_command(project, str(data.get("command", "")), event.get("cwd", "")):
        # The command shows a project file, such as a document or a test that quotes the message.
        return 0
    # A failed command gives its output in "error". A command that passed gives it in "tool_response".
    text = str(event.get("error") or "") if name == "PostToolUseFailure" else response_text(event.get("tool_response"))
    lines = [match.group(0).strip() for match in MISSING_LINE.finditer(text)]
    if not lines or not STOP_LINE.search(text):
        return 0
    record_missing(project, event, lines)
    return block("\n".join([MISSING_TOOL_STOP, *lines[:20]]))


# Return True when the project has each file and each program that the entry needs.
def ready(project: Path, needs: list[str]) -> tuple[bool, str]:
    """A name with a "/" or a "." is a file in the project. Other names are programs.
    "a|b" means that one of the two is sufficient."""
    for need in needs:
        if not any(shutil.which(choice) if "/" not in choice and "." not in choice else (project / choice).exists()
                   for choice in need.split("|")):
            return False, f"{need.replace('|', ' or ')} is missing"
    return True, ""


# Return True when the project installed one of the skills.
def has_skill(project: Path, skills: str | list[str]) -> bool:
    names = [skills] if isinstance(skills, str) else skills
    return any((project / folder / name / "SKILL.md").is_file() for folder in SKILL_FOLDERS for name in names)


# Run one command in the project folder, with a time limit. Return the exit code and the output.
def run(project: Path, command: list[str], timeout: int) -> tuple[int, str]:
    """"{python}" is the Python program that runs this hook. A program name gets its full path, so that
    Windows also finds programs such as npx.cmd."""
    command = [sys.executable if part == "{python}" else part for part in command]
    if "/" not in command[0]:
        command[0] = shutil.which(command[0]) or command[0]
    env = {**os.environ, **SAFE_ENV}
    try:
        process = subprocess.Popen(command, cwd=project, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                   text=True, start_new_session=os.name == "posix")
    except OSError as error:
        return 127, str(error)
    try:
        stdout, stderr = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        # Stop the child programs too, such as the node program that npx starts.
        if os.name == "posix":
            try:
                os.killpg(process.pid, 9)
            except OSError:
                pass
        process.kill()
        process.communicate()
        return 124, f"stopped after {timeout} seconds"
    return process.returncode, TERMINAL_CODE.sub("", stdout + stderr).strip()


# The PostToolUse hook: record the changed file, then format it.
def after_edit(event: dict) -> int:
    """A formatter problem does not block. Exit 2 shows the output to the agent, after the edit."""
    project = project_root(event)
    data = event.get("tool_input") or {}
    path = data.get("file_path") or data.get("notebook_path")
    relative = project_path(project, path, event.get("cwd", "")) if path else None
    if relative is None or not (project / relative).is_file():
        return 0
    record = changes_file(project, event)
    record.parent.mkdir(parents=True, exist_ok=True)
    with record.open("a", encoding="utf-8") as handle:
        handle.write(relative + "\n")
    rules = load_rules(project)
    record_reads(project, event, [rule["read"] for rule in rules.get("read_first", []) if rule.get("read") == relative])
    result = 0
    for formatter in rules.get("formatters", []):
        if not has_skill(project, formatter["skill"]) or not matches(relative, formatter["files"]):
            continue
        if not ready(project, formatter.get("needs", []))[0]:
            continue
        command = [relative if part == "{file}" else part for part in formatter["command"]]
        code, output = run(project, command, formatter.get("timeout", 30))
        if code not in formatter.get("ok_codes", [0]):
            print(f"{formatter['name']} could not format {relative} (exit {code}):\n{tail(output)}", file=sys.stderr)
            result = 2
        break

    # The edit tool ran, so the edit is approved. Record the content after the formatter, for the integrity check.
    protected = expand(rules.get("integrity", {}).get("paths", []), rules["paths"])
    if matches(relative, protected, ignore_case=True) and (project / relative).is_file():
        record_approved(project, event, relative, hashlib.sha256((project / relative).read_bytes()).hexdigest())
    return result


# Return the last lines of a command output.
def tail(output: str) -> str:
    lines = output.splitlines()
    return "\n".join((["..."] if len(lines) > OUTPUT_LINES else []) + lines[-OUTPUT_LINES:])


# Return the files that the agent changed in this session, which still exist in the project.
def changed_files(project: Path, event: dict) -> list[str]:
    """SubagentStop reads the record of that agent. Stop reads each record of the session."""
    record = changes_file(project, event)
    records = [record] if event.get("hook_event_name") == "SubagentStop" else sorted(record.parent.glob("*.txt"))
    files = set()
    for path in records:
        if path.is_file():
            files.update(line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
    return sorted(file for file in files if (project / file).is_file())


# Return True when a need names only project files, such as a config file. Other needs name a program.
def file_need(need: str) -> bool:
    return all("/" in choice or "." in choice for choice in need.split("|"))


# Run each check that applies to the changed files. Return one result for each check.
# A missing program stops the gate before any check runs: those results have "missing". A missing project
# file, such as a config file, makes only that check NOT RUN.
def run_checks(project: Path, files: list[str], rules: dict, event: dict | None = None) -> list[dict]:
    results, missing, applicable = [], [], []
    for check in rules.get("checks", []):
        if not has_skill(project, check["skill"]):
            continue
        # A check's "except" patterns leave out files that are not deliverables, such as run records.
        selected = [file for file in files if matches(file, check["files"]) and not matches(file, check.get("except", []))]
        if not selected:
            continue
        needs = check.get("needs", [])
        ok, reason = ready(project, [need for need in needs if file_need(need)])
        if not ok:
            results.append({"name": check["name"], "result": "NOT RUN", "detail": reason})
            continue
        ok, reason = ready(project, [need for need in needs if not file_need(need)])
        if not ok:
            missing.append({"name": check["name"], "result": "NOT RUN", "detail": reason, "missing": True})
            continue
        applicable.append((check, selected))
    if missing:
        return results + missing
    end = time.monotonic() + STOP_BUDGET
    for check, selected in applicable:
        left = int(end - time.monotonic())
        if left < 1:
            results.append({"name": check["name"], "result": "NOT RUN", "detail": f"the stop checks used all {STOP_BUDGET} seconds"})
            continue
        if check.get("fix"):
            fixed = apply_fix(project, event or {}, rules, check, selected, min(check.get("timeout", 60), left))
            if fixed:
                results.append({"name": check["name"], "result": "FIXED", "detail": ", ".join(fixed)})
            left = max(1, int(end - time.monotonic()))
        command = []
        for part in check["command"]:
            command += selected if part == "{files}" else [part]
        code, output = run(project, command, min(check.get("timeout", 60), left))
        if code == 127 or code == 124:
            results.append({"name": check["name"], "result": "NOT RUN", "detail": output[:200], "missing": code == 127})
        else:
            results.append({"name": check["name"], "result": "PASS" if code == 0 else "FAIL", "detail": tail(output) if code else ""})
    return results


# Apply the safe fixes of a check to the changed files, before the check runs. Return the files that changed.
# The fix runs at the stop, not after each edit: after one edit, a fix can remove an import that the next edit uses.
def apply_fix(project: Path, event: dict, rules: dict, check: dict, selected: list[str], timeout: int) -> list[str]:
    before = {file: (project / file).read_bytes() for file in selected if (project / file).is_file()}
    command = []
    for part in check["fix"]:
        command += selected if part == "{files}" else [part]
    run(project, command, timeout)  # The exit code does not matter. The check after the fix reports each problem that is left.

    # A fixed protected file keeps its approval, as after a formatter.
    protected = expand(rules.get("integrity", {}).get("paths", []), rules["paths"])
    fixed = []
    for file, content in before.items():
        path = project / file
        if path.is_file() and path.read_bytes() != content:
            fixed.append(file)
            if event and matches(file, protected, ignore_case=True):
                record_approved(project, event, file, hashlib.sha256(path.read_bytes()).hexdigest())
    return fixed


# Return a fingerprint of the changed files and the rules, so that the gate does not run the same checks two times.
def state_fingerprint(project: Path, files: list[str]) -> str:
    digest = hashlib.sha256(CHECKS_FILE.read_bytes())
    for file in files:
        digest.update(file.encode("utf-8") + b"\0" + (project / file).read_bytes())
    return digest.hexdigest()


# The Stop and SubagentStop hook: block the stop one time when a fast check fails.
def stop_gate(event: dict) -> int:
    project, role = project_root(event), event_role(event)
    rules = load_rules(project)
    if role in rules.get("stop_gate_skip", []):
        return 0

    # The integrity check covers the whole session, so it runs at the stop of the main session.
    if event.get("hook_event_name") == "Stop":
        reported = integrity_check(project, event, rules)
        if reported is not None:
            return reported
    files = changed_files(project, event)
    if not files:
        return 0
    last_file = project / STATE / "last-check.json"
    fingerprint = state_fingerprint(project, files)
    try:
        last = json.loads(last_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        last = {}
    if last.get("fingerprint") == fingerprint and last.get("status") == "PASS":
        return 0
    results = run_checks(project, files, rules, event)
    fixed = [f"Stop check: {result['name']} fixed lint problems in {result['detail']}. Read each file again before you edit it."
             for result in results if result["result"] == "FIXED"]
    missing = [result for result in results if result.get("missing")]
    if missing and not event.get("stop_hook_active"):
        # A check cannot run. Stop the work one time, so that the agent asks the owner. Do not guess a result.
        last_file.parent.mkdir(parents=True, exist_ok=True)
        last_file.write_text(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "role": role, "status": "missing-dependency",
                                         "fingerprint": fingerprint, "files": files, "results": results}, indent=2) + "\n",
                             encoding="utf-8")
        found = [f"MISSING DEPENDENCY {result['detail']} (needed by: {result['name']})" for result in missing]
        record_missing(project, event, found)
        lines = ["Stop check: STOPPED. No check ran, because a tool is missing.", MISSING_TOOL_STOP, *found]
        return block("\n".join(lines))
    failed = [result for result in results if result["result"] == "FAIL"]
    not_run = [result for result in results if result["result"] == "NOT RUN"]
    status = "PASS" if not failed else "needs-review" if event.get("stop_hook_active") else "FAIL"
    last_file.parent.mkdir(parents=True, exist_ok=True)
    last_file.write_text(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "role": role, "status": status,
                                     "fingerprint": fingerprint, "files": files, "results": results}, indent=2) + "\n",
                         encoding="utf-8")
    if status == "FAIL":
        lines = [(f"Stop check: {len(failed)} check(s) failed on the files that you changed. Fix each failure in those files,"
                  " then run the check again. When you cannot fix a failure, or it is in a file that you did not change,"
                  " stop and report it as FAIL with the reason."), *fixed]
        for result in failed:
            lines += [f"FAIL {result['name']}", result["detail"]]
        return block("\n".join(lines))
    notes = list(fixed)
    if status == "needs-review":
        notes.append("Stop check: the checks still fail after one more try. Result: needs-review. "
                     "Report each failed check to the owner. See .claude/hooks/state/last-check.json.")
    notes += [f"Stop check: NOT RUN {result['name']}: {result['detail']}" for result in not_run]
    if any(result.get("missing") for result in not_run):
        notes.append("MISSING DEPENDENCY: a check did not run because a tool is missing. Tell the owner the tool and its "
                     "install command now, and ask: \"Do you want to install it, or should I?\" Give the dependency report "
                     "from the dependencies skill before an install. Until then, report the check as NOT RUN. "
                     "A check that did not run stops the merge.")
    if notes:
        print(json.dumps({"systemMessage": "\n".join(notes)}))
    return 0


# Return the main working folder of the repository, so that a run in a worktree logs to one file.
def main_folder(project: Path) -> Path:
    try:
        result = subprocess.run(["git", "-C", str(project), "rev-parse", "--path-format=absolute", "--git-common-dir"],
                                capture_output=True, text=True, timeout=5, check=False)
    except (OSError, subprocess.SubprocessError):
        return project
    common = Path(result.stdout.strip())
    return common.parent if result.returncode == 0 and common.name == ".git" else project


# Return the first user message of a transcript, as text.
def first_message(entries: list[dict]) -> str:
    for entry in entries:
        if entry.get("type") == "user":
            content = (entry.get("message") or {}).get("content", "")
            if isinstance(content, list):
                return " ".join(str(part.get("text", "")) for part in content if isinstance(part, dict))
            return str(content)
    return ""


# Add the tokens of each model in a transcript. Count each message ID one time.
def transcript_usage(entries: list[dict]) -> dict[str, dict[str, int]]:
    """Claude Code can write one message on more than one line, with the same usage. The last line wins."""
    messages: dict[str, tuple[str, dict]] = {}
    for number, entry in enumerate(entries):
        message = entry.get("message") or {}
        usage = message.get("usage")
        if entry.get("type") == "assistant" and isinstance(usage, dict):
            messages[message.get("id") or f"line-{number}"] = (message.get("model") or "unknown", usage)
    models: dict[str, dict[str, int]] = {}
    for model, usage in messages.values():
        total = models.setdefault(model, {"requests": 0, "input": 0, "cache_write": 0, "cache_read": 0, "output": 0})
        total["requests"] += 1
        total["input"] += int(usage.get("input_tokens") or 0)
        total["cache_write"] += int(usage.get("cache_creation_input_tokens") or 0)
        total["cache_read"] += int(usage.get("cache_read_input_tokens") or 0)
        total["output"] += int(usage.get("output_tokens") or 0)
    return models


# Return the start of a run and its duration in milliseconds, from the timestamps of the transcript lines.
def run_times(entries: list[dict]) -> tuple[str, int | None]:
    """The start is the first timestamp, in UTC. The duration is from the first to the last timestamp.
    The duration includes the time that the run waits for a person. Without timestamps, the start is now
    and the duration is None."""
    moments = []
    for entry in entries:
        try:
            moment = datetime.fromisoformat(str(entry.get("timestamp", "")).replace("Z", "+00:00"))
        except ValueError:
            continue
        moments.append(moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc))
    if not moments:
        return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), None
    first, last = min(moments), max(moments)
    return first.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), round((last - first).total_seconds() * 1000)


# Return the name of the agent: from the event, or from the .meta.json file next to the agent transcript.
def agent_name(event: dict, transcript: Path) -> str:
    if event.get("hook_event_name") != "SubagentStop":
        return "main"
    if event.get("agent_type"):
        return str(event["agent_type"])
    try:
        meta = json.loads(transcript.with_suffix(".meta.json").read_text(encoding="utf-8"))
        return str(meta.get("agentType") or "unknown")
    except (OSError, json.JSONDecodeError):
        return "unknown"


# Return the tier of an agent: the suffix of a tier copy, or the role tier in models.json.
def agent_tier(name: str, project: Path) -> str:
    suffix = TIER_SUFFIX.search(name)
    if suffix:
        return suffix.group(1)
    try:
        models = json.loads((project / MODELS_FILE).read_text(encoding="utf-8"))
        return str(models.get("roles", {}).get(name, {}).get("tier", ""))
    except (OSError, json.JSONDecodeError, AttributeError):
        return ""


# The Stop and SubagentStop hook: add the token use of the run to the usage log. Never blocks.
def usage_log(event: dict) -> int:
    try:
        project = project_root(event)
        path = event.get("agent_transcript_path") if event.get("hook_event_name") == "SubagentStop" else None
        transcript = Path(path or event.get("transcript_path") or "")
        if not transcript.is_file():
            return 0
        entries = []
        for line in transcript.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                continue
        models = transcript_usage(entries)
        if not models:
            return 0
        name = agent_name(event, transcript)
        task = TASK_ID.search(first_message(entries))
        start, duration_ms = run_times(entries)
        record = {
            "start": start,
            "duration_ms": duration_ms,
            "session": str(event.get("session_id", "")),
            "agent_id": str(event.get("agent_id", "")) if name != "main" else "",
            "agent": name,
            "tier": agent_tier(name, project) if name != "main" else "",
            "task": task.group(0) if task else "",
            "models": models,
        }
        log = main_folder(project) / STATE / USAGE_LOG
        log.parent.mkdir(parents=True, exist_ok=True)
        with log.open("a", encoding="utf-8") as file:
            file.write(json.dumps(record, sort_keys=True) + "\n")
    except Exception as error:  # noqa: BLE001 - The usage log must never stop the session. Report and allow.
        print(f"hooks.py usage-log: {error}", file=sys.stderr)
    return 0


# Read the hook input, and run the hook that the first argument names.
def main(arguments: list[str]) -> int:
    hooks = {"guard": guard, "after-edit": after_edit, "after-read": after_read, "stop-gate": stop_gate, "usage-log": usage_log,
             "missing-tool": missing_tool}
    if len(arguments) != 1 or arguments[0] not in hooks:
        print(f"usage: hooks.py {{{'|'.join(hooks)}}}", file=sys.stderr)
        return 1
    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, UnicodeDecodeError):
        print("hooks.py: the hook input is not JSON", file=sys.stderr)
        return 2 if arguments[0] == "guard" else 1
    if arguments[0] != "guard":
        return hooks[arguments[0]](event if isinstance(event, dict) else {})
    # The guard is a control. An error blocks the tool call, because exit 1 would let the call go ahead.
    try:
        return guard(event if isinstance(event, dict) else {})
    except Exception as error:  # noqa: BLE001 - Block on each error, and show the reason.
        return block(f"hooks.py guard failed, so the tool call is blocked: {type(error).__name__}: {error}")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
