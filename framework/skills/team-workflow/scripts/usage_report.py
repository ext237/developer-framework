#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT
# Source: https://github.com/ext237/developer-framework

"""Report the token use of each agent run: Claude Code runs and Codex runs.

Usage: usage_report.py [--log FILE] [--root DIR] [--codex-sessions DIR] [--claude-sessions DIR] [--since YYYY-MM-DD]
                       [--by agent|task|tier|model|runtime] [--top N] [--json] [--export FILE]
       usage_report.py --probation [--activity FILE] [--root DIR]

--export adds each run to the activity file, agent-logs/activity.csv. A spreadsheet can open it.
The file has one row for each model of each run. A run that is in the file already gets the new
totals. A row stays in the file after its log or session file is gone. The result column comes
from the hand-back of the run in .agents/runs/<task ID>/hand-back-<role>.md, such as Done or
Escalated. A row keeps its first result. So export after each hand-back.

--probation prints the probation status of the developer model of each tier, from the activity file.
A tier is on probation until its model has 3 clean tasks in a row. A clean task has a Done result,
no Blocking or Major finding in .agents/runs/<task ID>/findings.md, and no "Rejected" or "Split" line in the
Work log of the task, such as "Rejected Escalated (t0): ..." or "Split into 2 parts (t0): ...". A failed task starts the count again, also
after the model was trusted. Agents run this option, and never open
the activity file.

The hooks.py usage-log hook writes one line at each stop: the agent, its tier, the task ID,
and the tokens of each model. A run can stop more than one time, and each line is a total
up to that stop. So the report uses only the last line of each run.

Codex does not run those hooks. Codex saves each session and each subagent in its own file in
~/.codex/sessions/. The report reads each file of this project: its folder is the project root, a
worktree of the project, or a folder in one of them, or its repository URL is the project's origin.
Codex counts cached tokens in its input total. The report moves them to cache_read.

A t0 run starts Claude Code in a worktree. When Git does not track the framework files, the worktree
has no hooks, so the log does not have the run. The report also reads the Claude Code session files of
each worktree in ~/.claude/projects/. It skips each session that the log has already.

Flags: the report flags each run that can use too much of the usage limits.
- A run on a higher tier than the **Tier:** of its task file.
- A main session on a t3 or t4 model. Use t2 for the main session, except for a feature spec or a task map.
- A t4 run with no task ID. t4 is only for a task.

Time: start is the date and time when the run started, in UTC (ISO 8601, such as 2026-12-16T21:12:00Z).
duration_ms is the time from the first to the last line of the run, in milliseconds. It includes the time
that the run waits for a person. A log line from before this field has no duration, and its start is the
time of its stop. An activity file with the old "time" column gets the new "start" column at the next export.

Tokens: input and cache_write are new input. cache_read is input from the prompt cache, at a
lower cost. output is the text that the model wrote. The report does not give a cost in money.

Exit codes: 0 = report written, 2 = no usage log.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys

DEFAULT_LOG = ".claude/hooks/state/usage.jsonl"
MODELS_FILE = ".agents/agents/models.json"
FIELDS = ("input", "cache_write", "cache_read", "output")
TIER_LINE = re.compile(r"^\*\*Tier:\*\*\s*(t\d)\b", re.M)
TASK_ID = re.compile(r"\b[A-Z][A-Z0-9]*-\d{3}-T\d{2,}\b")
TIER_SUFFIX = re.compile(r"-(t\d+)$")
CODEX_SESSIONS = Path.home() / ".codex" / "sessions"
CLAUDE_SESSIONS = Path.home() / ".claude" / "projects"
HIGH_TIERS = ("t3", "t4")
CSV_FIELDS = ("start", "duration_ms", "feature", "task", "runtime", "agent", "tier", "model", "input", "cache_write", "cache_read",
              "output", "total", "result", "flags", "session", "agent_id")
DEFAULT_ACTIVITY = "agent-logs/activity.csv"
RUNS_FOLDER = ".agents/runs"
CLEAN_TASKS = 3  # The clean tasks in a row that end the probation of a model.
SERIOUS = re.compile(r"^\|[^|]*\|[^|]*\|\s*(Blocking|Major)\s*\|", re.M)  # A Blocking or Major row in findings.md.
RESULT_LINE = re.compile(r"^\*\*Result:\*\*\s*(.+?)\s*$", re.M)


# Return the start of a run. A log line from before the start field has only "time": the time of its stop.
def run_start(record: dict) -> str:
    return str(record.get("start") or record.get("time") or "")


# Return the first timestamp in UTC and the milliseconds from the first to the last timestamp, or ("", None).
def run_times(stamps: list[str]) -> tuple[str, int | None]:
    moments = []
    for stamp in stamps:
        try:
            moment = datetime.fromisoformat(str(stamp).replace("Z", "+00:00"))
        except ValueError:
            continue
        moments.append(moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc))
    if not moments:
        return "", None
    first, last = min(moments), max(moments)
    return first.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), round((last - first).total_seconds() * 1000)


# Read the log. Keep the last line of each run: one run is one session and one agent ID.
def read_runs(log: Path, since: str) -> list[dict]:
    """A damaged line is skipped, so that one bad write does not stop the report."""
    runs: dict[tuple[str, str], dict] = {}
    for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(record, dict) or run_start(record) < since:
            continue
        record["start"] = run_start(record)
        runs[(str(record.get("session", "")), str(record.get("agent_id", "")))] = record
    return list(runs.values())


# Read one Codex session file: the first session_meta, the model, the last token total, and the task IDs.
def parse_codex_file(path: Path) -> tuple[dict, str, dict, list[str], list[str]]:
    """A subagent file also holds a copy of the parent history, so the first session_meta describes the file.
    The last value is the timestamp of each line, for the start and the duration."""
    meta: dict = {}
    model, total, tasks, stamps = "unknown", {}, [], []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        payload, kind = entry.get("payload") or {}, entry.get("type")
        if entry.get("timestamp"):
            stamps.append(str(entry["timestamp"]))
        if kind == "session_meta" and not meta:
            meta = payload
        elif kind == "turn_context" and payload.get("model"):
            model = str(payload["model"])
        elif payload.get("type") == "token_count" and payload.get("info"):
            total = payload["info"].get("total_token_usage") or {}
        elif kind == "response_item" and payload.get("role") == "user":
            tasks += TASK_ID.findall(json.dumps(payload.get("content")))
    return meta, model, total, tasks, stamps


# Change a Codex token total to the fields of the usage log. Codex counts the cached tokens in its input.
def codex_usage(total: dict) -> dict[str, int]:
    cached = int(total.get("cached_input_tokens") or 0)
    return {"requests": 0, "input": max(int(total.get("input_tokens") or 0) - cached, 0),
            "cache_write": int(total.get("cache_write_input_tokens") or 0), "cache_read": cached,
            "output": int(total.get("output_tokens") or 0)}


# Return the git output of one command in the project, or "" when git fails.
def git(root: Path, *arguments: str) -> str:
    try:
        result = subprocess.run(["git", "-C", str(root), *arguments], capture_output=True, text=True, timeout=10, check=False)
    except (OSError, subprocess.SubprocessError):
        return ""
    return result.stdout.strip() if result.returncode == 0 else ""


# Return a repository URL without ".git" and "/" at the end, so that two forms of one URL match.
def same_url(url: str) -> str:
    url = url.strip().rstrip("/")
    return url[:-4] if url.endswith(".git") else url


# Return the folders and the origin URL of the project. A worktree is next to the project, not in it.
def project_identity(root: Path) -> tuple[list[Path], str]:
    folders = [root.resolve()]
    for line in git(root, "worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree "):
            folders.append(Path(line[9:]).resolve())
    return folders, same_url(git(root, "remote", "get-url", "origin"))


# Return True when a Codex session belongs to the project: by its folder, or by its repository URL.
def in_project(meta: dict, folders: list[Path], origin: str) -> bool:
    folder = Path(str(meta.get("cwd") or "/")).resolve()  # Resolve the links, as for the project folders.
    if any(folder == item or item in folder.parents for item in folders):
        return True
    url = same_url(str((meta.get("git") or {}).get("repository_url") or ""))
    return bool(origin) and url == origin


# Read one Codex session file. Return a run in the format of the usage log, or None for another project.
def codex_run(path: Path, folders: list[Path], origin: str, roles: dict) -> dict | None:
    """The task ID is the last one in the user messages, because the handoff comes after the copied history."""
    meta, model, total, tasks, stamps = parse_codex_file(path)
    if not total or not in_project(meta, folders, origin):
        return None
    agent = str(meta.get("agent_role") or "main")
    suffix = TIER_SUFFIX.search(agent)
    tier = suffix.group(1) if suffix else ("" if agent == "main" else str(roles.get(agent, {}).get("tier", "")))
    start, duration_ms = run_times([str(meta.get("timestamp", "")), *stamps] if meta.get("timestamp") else stamps)
    return {"start": start, "duration_ms": duration_ms, "session": str(meta.get("id", path.stem)), "agent_id": "",
            "agent": agent, "runtime": "codex", "task": tasks[-1] if tasks else "", "tier": tier,
            "models": {model: codex_usage(total)}}


# Read the Codex session files of the project, from the given date.
def read_codex_runs(folder: Path, root: Path, since: str) -> list[dict]:
    """The session files are in <folder>/YYYY/MM/DD/. A folder before the --since date is skipped."""
    try:
        roles = json.loads((root / MODELS_FILE).read_text(encoding="utf-8")).get("roles", {})
    except (OSError, json.JSONDecodeError):
        roles = {}
    runs = []
    folders, origin = project_identity(root)
    for path in sorted(folder.glob("*/*/*/*.jsonl")):
        day = "-".join(path.parent.parts[-3:])
        if since and day < since[:10]:
            continue
        run = codex_run(path, folders, origin, roles)
        if run and run["start"] >= since:
            runs.append(run)
    return runs


# Return the name of the Claude Code session folder of a project folder: each character that is not a letter or a digit is "-".
def claude_folder_name(folder: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", folder)


# Add the tokens of each model in a Claude Code session file. Count each message ID one time.
def claude_usage(entries: list[dict]) -> dict[str, dict[str, int]]:
    """The same rule as the hooks.py usage-log hook: one message can be on more than one line, and the last line wins."""
    messages: dict[str, tuple[str, dict]] = {}
    for number, entry in enumerate(entries):
        message = entry.get("message") or {}
        if entry.get("type") == "assistant" and isinstance(message.get("usage"), dict):
            messages[message.get("id") or f"line-{number}"] = (message.get("model") or "unknown", message["usage"])
    models: dict[str, dict[str, int]] = {}
    for model, usage in messages.values():
        total = models.setdefault(model, {"requests": 0, "input": 0, "cache_write": 0, "cache_read": 0, "output": 0})
        total["requests"] += 1
        total["input"] += int(usage.get("input_tokens") or 0)
        total["cache_write"] += int(usage.get("cache_creation_input_tokens") or 0)
        total["cache_read"] += int(usage.get("cache_read_input_tokens") or 0)
        total["output"] += int(usage.get("output_tokens") or 0)
    return models


# Read one Claude Code session file of a worktree. Return a run in the format of the usage log, or None.
def worktree_run(path: Path, tasks: dict[str, str]) -> dict | None:
    """The tier comes from the task file, because the hooks did not record the agent."""
    entries = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(entry, dict):
            entries.append(entry)
    models = claude_usage(entries)
    if not models:
        return None
    start, duration_ms = run_times([str(entry["timestamp"]) for entry in entries if entry.get("timestamp")])
    prompt = next((json.dumps((entry.get("message") or {}).get("content")) for entry in entries if entry.get("type") == "user"), "")
    task = TASK_ID.search(prompt)
    task_id = task.group(0) if task else ""
    return {"start": start, "duration_ms": duration_ms, "session": path.stem, "agent_id": "", "agent": "worktree", "runtime": "claude",
            "task": task_id, "tier": tasks.get(task_id, ""), "models": models}


# Read the Claude Code session files of each worktree of the project. Skip each session that the log has.
def read_worktree_runs(folder: Path, root: Path, since: str, logged: set[str]) -> list[dict]:
    """The main folder is not read: its sessions have the hooks. Subagent files are in a subfolder, and are not read."""
    raw = [line[9:] for line in git(root, "worktree", "list", "--porcelain").splitlines() if line.startswith("worktree ")]
    main = {str(root.resolve()), str(Path(raw[0]).resolve())} if raw else {str(root.resolve())}
    names = {claude_folder_name(item) for path in raw for item in (path, str(Path(path).resolve())) if item not in main}
    tasks = task_tiers(root)
    runs = []
    for name in sorted(names):
        for path in sorted((folder / name).glob("*.jsonl")):
            run = None if path.stem in logged else worktree_run(path, tasks)
            if run and run["start"] >= since:
                runs.append(run)
    return runs


# Add the tokens of all models of one run.
def run_total(record: dict) -> dict[str, int]:
    total = dict.fromkeys(FIELDS, 0)
    for usage in (record.get("models") or {}).values():
        for name in FIELDS:
            total[name] += int(usage.get(name) or 0)
    return total


# Return the tier of each model name in models.json, for the main session check.
def model_tiers(root: Path) -> dict[str, str]:
    """A Claude Code alias, such as "opus", matches each model ID that contains it.
    When two tiers share a model, such as opus for t3 and t4, the lower tier wins."""
    try:
        models = json.loads((root / MODELS_FILE).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    names: dict[str, str] = {}
    for tier, entry in sorted(models.get("tiers", {}).items()):
        for key in ("claude", "codex"):
            if entry.get(key):
                names.setdefault(str(entry[key]), tier)
    return names


# Return the tier of one model ID, or "" when models.json does not name the model.
def tier_of(model: str, names: dict[str, str]) -> str:
    found = sorted(tier for name, tier in names.items() if name and name in model)
    return found[0] if found else ""


# Return the **Tier:** of each task file in a milestone feature.
def task_tiers(root: Path) -> dict[str, str]:
    tiers: dict[str, str] = {}
    paths = list((root / "docs" / "milestones").glob("milestone-[0-9]*/*/tasks/*.md"))
    for path in sorted(paths):
        match = TIER_LINE.search(path.read_text(encoding="utf-8", errors="replace"))
        task = re.match(r"^([A-Z][A-Z0-9]*-\d{3}-T\d{2,})", path.name)
        if match and task:
            tiers[task.group(1)] = match.group(1)
    return tiers


# Return the flags for one run.
def run_flags(record: dict, names: dict[str, str], tasks: dict[str, str]) -> list[str]:
    flags = []
    tier, task = str(record.get("tier", "")), str(record.get("task", ""))
    if task in tasks and tier and tier > tasks[task]:
        flags.append(f"tier {tier} is above the task tier {tasks[task]}")
    if record.get("agent") == "main":
        high = sorted({tier_of(model, names) for model in record.get("models", {})} & set(HIGH_TIERS))
        if high:
            flags.append(f"main session on a {high[-1]} model; use t2, except for a feature spec or a task map")
    if tier == "t4" and not task:
        flags.append("t4 run with no task ID")
    return flags


# Add one run's tokens to one group: [number of runs, tokens].
def add_to_group(group: list, usage: dict) -> None:
    group[0] += 1
    for name in FIELDS:
        group[1][name] += int(usage.get(name) or 0)


# Group the runs, and add the tokens of each group.
def group_runs(runs: list[dict], by: str) -> list[tuple[str, int, dict[str, int]]]:
    """By model, one run adds to the group of each model that it used."""
    groups: dict[str, list] = defaultdict(lambda: [0, dict.fromkeys(FIELDS, 0)])
    for record in runs:
        if by == "model":
            for model, usage in (record.get("models") or {}).items():
                add_to_group(groups[model], usage)
        else:
            add_to_group(groups[str(record.get(by) or "(none)")], run_total(record))
    rows = [(key, count, total) for key, (count, total) in groups.items()]
    return sorted(rows, key=lambda row: -(row[2]["input"] + row[2]["cache_write"] + row[2]["output"]))


# Print one table with a row for each group.
def print_table(title: str, rows: list[tuple[str, int, dict[str, int]]]) -> None:
    print(f"\n{title}\n")
    print(f"| {title.split()[-1].capitalize()} | Runs | Input | Cache write | Cache read | Output |")
    print("| --- | ---: | ---: | ---: | ---: | ---: |")
    for key, count, total in rows:
        print(f"| {key} | {count} | {total['input']:,} | {total['cache_write']:,} | {total['cache_read']:,} | {total['output']:,} |")


# Return the role of an agent: developer-t1 is developer, and a t0 run in a worktree is developer.
def agent_role(agent: str) -> str:
    return "developer" if agent == "worktree" else TIER_SUFFIX.sub("", agent)


# Return the result of the run's hand-back, or "" when there is no hand-back file.
def handback_result(root: Path, record: dict) -> str:
    task = str(record.get("task", ""))
    path = root / RUNS_FOLDER / task / f"hand-back-{agent_role(str(record.get('agent', '')))}.md"
    if not task or not path.is_file():
        return ""
    match = RESULT_LINE.search(path.read_text(encoding="utf-8", errors="replace"))
    return match.group(1) if match else ""


# Return the CSV rows of one run: one row for each model.
def csv_rows(record: dict) -> list[dict]:
    task = str(record.get("task", ""))
    feature = re.sub(r"-T\d+$", "", task)
    rows = []
    for model, usage in (record.get("models") or {}).items():
        duration = record.get("duration_ms")
        row = {"start": run_start(record), "duration_ms": "" if duration is None else int(duration), "feature": feature, "task": task, "runtime": record.get("runtime", ""),
               "agent": record.get("agent", ""), "tier": record.get("tier", ""), "model": model,
               "result": record.get("result", ""), "flags": "; ".join(record.get("flags", [])), "session": record.get("session", ""),
               "agent_id": record.get("agent_id", "")}
        row.update({name: int(usage.get(name) or 0) for name in FIELDS})
        row["total"] = sum(row[name] for name in FIELDS)
        rows.append(row)
    return rows


# Add the runs to the CSV file. A row with the same runtime, session, agent ID, and model gets the new values.
def export_csv(runs: list[dict], path: Path) -> tuple[int, int]:
    """Returns the number of rows in the file, and the number of new rows."""
    def key(row: dict) -> tuple:
        return tuple(str(row.get(name, "")) for name in ("runtime", "session", "agent_id", "model"))
    rows: dict[tuple, dict] = {}
    if path.is_file():
        with path.open(newline="", encoding="utf-8") as file:
            rows = {key(row): row for row in csv.DictReader(file)}
        for row in rows.values():  # A file from before the start column has "time". Keep its value as the start.
            row.setdefault("start", row.pop("time", ""))
            row.setdefault("duration_ms", "")
    before = len(rows)
    for record in runs:
        for row in csv_rows(record):
            old = rows.get(key(row), {})
            row["result"] = old.get("result") or row["result"]  # A row keeps the result of its own hand-back.
            rows[key(row)] = row
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(sorted(rows.values(), key=lambda row: str(row.get("start", ""))))
    return len(rows), len(rows) - before


# Return True when the task failed the probation of the tier: a serious finding, or a rejected question or claim of the tier.
def task_failed(root: Path, task: str, tier: str) -> bool:
    findings = root / RUNS_FOLDER / task / "findings.md"
    if findings.is_file() and SERIOUS.search(findings.read_text(encoding="utf-8", errors="replace")):
        return True
    paths = list((root / "docs" / "milestones").glob(f"milestone-[0-9]*/*/tasks/{task}-*.md"))
    for path in paths:
        log = path.read_text(encoding="utf-8", errors="replace").split("## Work log", 1)
        # A split also fails the probation: the first try of the tier did not pass the tests.
        if len(log) == 2 and re.search(rf"(?:Rejected \w+|Split into \d+ parts) \({tier}\)", log[1]):
            return True
    return False


# Return the probation lines: the developer model of each tier, and its clean tasks in a row.
def probation(root: Path, activity: Path) -> list[str]:
    """The model of a tier is the model of its last developer row. A changed model starts again at 0."""
    with activity.open(newline="", encoding="utf-8") as file:
        rows = [row for row in csv.DictReader(file)
                if agent_role(row.get("agent", "")) == "developer" and row.get("tier") and row.get("task")
                and row.get("model") not in ("", "unknown")]
    lines = []
    for tier in sorted({row["tier"] for row in rows}):
        tier_rows = sorted((row for row in rows if row["tier"] == tier), key=run_start)
        model = tier_rows[-1]["model"]

        # The tasks of this model at this tier, in the order of their last run.
        last: dict[str, str] = {}
        done: set[str] = set()
        for row in tier_rows:
            if row["model"] == model:
                last[row["task"]] = run_start(row)
                if row.get("result") == "Done":
                    done.add(row["task"])
        streak, trusted, failed = 0, False, ""
        for task in sorted(last, key=last.get):
            if task_failed(root, task, tier):
                streak, failed, trusted = 0, task, False
            elif task in done:
                streak += 1
                trusted = trusted or streak >= CLEAN_TASKS
        if trusted:
            lines.append(f"{tier}  {model}  trusted")
        else:
            note = f". Last failed task: {failed}" if failed else ""
            lines.append(f"{tier}  {model}  ON PROBATION: {streak}/{CLEAN_TASKS} clean tasks{note}")
    return lines


# Read the Claude Code runs from the usage log and the worktree session files, and the Codex runs from the session folder.
def collect_runs(log: Path, codex: Path | None, claude: Path | None, root: Path, since: str) -> list[dict]:
    runs = read_runs(log, since) if log.is_file() else []
    for record in runs:
        record.setdefault("runtime", "claude")
    if claude is not None and claude.is_dir():
        logged = {str(record.get("session", "")) for record in (read_runs(log, "") if log.is_file() else [])}
        runs += read_worktree_runs(claude, root, since, logged)
    if codex is not None and codex.is_dir():
        runs += read_codex_runs(codex, root, since)
    return runs


# Print the runs with the most tokens, and the flags.
def print_largest_and_flags(runs: list[dict], top: int) -> None:
    largest = sorted(runs, key=lambda r: -(r["total"]["input"] + r["total"]["cache_write"] + r["total"]["output"]))
    print_table("Largest runs by run", [(f"{r.get('time', '')} {r.get('agent', '')} {r.get('task') or '(no task)'}", 1, r["total"])
                                        for r in largest[:top]])
    print("\nFlags\n")
    flagged = [record for record in runs if record["flags"]]
    for record in flagged:
        for flag in record["flags"]:
            print(f"- {record.get('time', '')} {record.get('agent', '')} {record.get('task') or '(no task)'}: {flag}")
    if not flagged:
        print("- None.")


# Read the arguments, and write the report.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=".", help="project root, for models.json and the task files")
    parser.add_argument("--log", help=f"usage log; default <root>/{DEFAULT_LOG}")
    parser.add_argument("--since", default="", help="only runs on or after this date, such as 2026-12-01")
    parser.add_argument("--codex-sessions", default=str(CODEX_SESSIONS), help="Codex session folder; \"none\" to skip")
    parser.add_argument("--claude-sessions", default=str(CLAUDE_SESSIONS), help="Claude Code session folder; \"none\" to skip")
    parser.add_argument("--by", choices=("agent", "task", "tier", "model", "runtime"), default="agent")
    parser.add_argument("--top", type=int, default=10, help="the number of largest runs to list")
    parser.add_argument("--json", action="store_true", help="write the runs and flags as JSON")
    parser.add_argument("--export", help=f"add the runs to this CSV file, such as {DEFAULT_ACTIVITY}")
    parser.add_argument("--probation", action="store_true", help="print the probation status of each tier")
    parser.add_argument("--activity", help=f"activity file for --probation; default <root>/{DEFAULT_ACTIVITY}")
    args = parser.parse_args()
    root = Path(args.root)

    # The probation status reads only the activity file.
    if args.probation:
        activity = Path(args.activity) if args.activity else root / DEFAULT_ACTIVITY
        if not activity.is_file():
            print(f"PROBATION: no activity file at {activity}. Run --export first.", file=sys.stderr)
            return 2
        lines = probation(root, activity)
        print("\n".join(lines) if lines else "PROBATION: no developer runs with a task.")
        return 0
    log = Path(args.log) if args.log else root / DEFAULT_LOG
    codex = Path(args.codex_sessions)
    claude = Path(args.claude_sessions) if args.claude_sessions != "none" else None
    runs = collect_runs(log, codex if args.codex_sessions != "none" else None, claude, root, args.since)
    if not log.is_file() and not runs:
        print(f"USAGE: no usage log at {log}, and no Codex or worktree session for this project.", file=sys.stderr)
        return 2

    names, tasks = model_tiers(root), task_tiers(root)
    for record in runs:
        record["total"] = run_total(record)
        record["flags"] = run_flags(record, names, tasks)
        record["result"] = handback_result(root, record)
    if args.export:
        total, new = export_csv(runs, Path(args.export))
        print(f"EXPORT: {args.export}: {total} rows, {new} new.", file=sys.stderr)
    if args.json:
        print(json.dumps(runs, indent=2, sort_keys=True))
        return 0

    # The summary, the group table, the largest runs, and the flags.
    flagged = [record for record in runs if record["flags"]]
    print(f"# Token use: {len(runs)} runs; {len(flagged)} flagged" + (f"; since {args.since}" if args.since else ""))
    print_table(f"Tokens by {args.by}", group_runs(runs, args.by))
    print_largest_and_flags(runs, args.top)
    if args.codex_sessions == "none" or not codex.is_dir():
        print(f"\nNot in this report: Codex runs. No Codex session folder at {codex}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
