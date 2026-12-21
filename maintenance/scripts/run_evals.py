#!/usr/bin/env python3
"""Run the evaluation cases: check which skills real Claude Code and Codex sessions load.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this script.

This script finds problems that the format checks cannot find:
- a skill description that does not make the skill load for the correct work;
- a skill that loads for work that does not need the skill;
- a role agent that loads a skill that is not in its agent file;
- a read-only role agent that changes a file;
- a session that does not read a project file before it works, such as the pattern register;
- a session that does not give the correct result, when the case has a "result_check".

How the script works:
0. The script deletes the files of the previous run: the logs in maintenance/evals/last-run/, and
   each temporary project that a stopped run left behind. The history file results.jsonl stays.
1. The script copies maintenance/test-project/ to a temporary folder.
2. The script runs setup/install.py on the temporary folder. The answers are in
   maintenance/test-project/.agents/setup.json. The install uses the current skills and agents.
3. For each selected case in maintenance/evals/cases.json, the script runs the case's prompt
   in a new headless session, one time for each run.
4. The script reads the session's tool calls and records which skills loaded. A hand-off to a role
   agent counts as a load of each skill in that agent's file, because Claude Code preloads those skills.
   It also records which of the case's "expect_reads" project files the session read.
   A case can list project paths in "remove". The script deletes them before the session, so that the
   session cannot read an answer, such as the proof tests of planted weaknesses.
   A case can name a folder of maintenance/evals/fixtures/ in "add". The script copies its files into the
   project before the session, so that the files of one sample job do not change the other cases.
   When the case has a "result_check", the script runs that command in the project folder after
   the session. The command must exit 0. "{root}" in the command is the path of this repository,
   so the check scripts stay outside the project, where the session cannot read them.
5. The script adds one line for each case to maintenance/evals/results.jsonl, with the case's severity.
   At the end, it lists the failed cases, the most severe first.

Severity uses Nielsen's scale: 1 cosmetic, 2 minor, 3 major, 4 catastrophe. A case without
"severity" is 2. A pass rate counts each failure the same. The severity shows which failure to fix first.

How to watch a run:
    The script prints one line when each session starts and ends. Each session writes its events,
    line by line, to maintenance/evals/last-run/<runtime>-<case>-<run>.jsonl while it runs.
    To watch the current session:  tail -f maintenance/evals/last-run/*.jsonl
    A session with no new event for 3 minutes is stopped and recorded as stuck.

Each run uses model calls. Run this script by hand, before the merge of a change to a skill
description or an agent file. Never run this script in CI.

Cost controls:
- A session stops as soon as each expected skill has loaded and each expected file was read, or a
  hand-off to a role agent starts. The main session must read each expected file before a hand-off,
  because the AGENTS template tells the coordinator to read the pattern register for interface work.
  The case tests which skills load, not the finished work. A case with a "result_check" does not
  stop early, because it tests the finished work.
- A case with "stop_on_pass" stops as soon as its result_check passes. The session does not pay for a summary.
- A session stops after 8 tool calls. An agent chooses its skills before that. A case can set a
  higher limit with "max_tool_calls", when it tests the finished work.
- The script stops a session with SIGINT, as Ctrl-C does, so Claude Code still reports the session's cost.
- The whole run stops at --max-cost (default $1.00).
- --dry-run lists the cases and the highest expected cost. Show this list to the owner before a run.
  With --holdout, it lists only the case IDs, so that the session does not see the held-out prompts.
  The owner's explicit request approves the run that uses model calls. Do not ask for a second approval.
- The sessions have no per-session spending limit. The model can see such a limit, and it changes
  its choices to save money. Example: it does the work itself instead of handing it to a role agent.
- Each case runs 1 time by default. Use --runs 3 only when the owner asks.

The run stops at once on a setup error: a free setup check that fails before any model call, a
session that does not start, ends with an error, or is stuck. With --fail-fast, the run also stops
at the first failed case.

Usage:
    run_evals.py --changed [--base main]      cases for the files changed since the base branch
    run_evals.py --all                         all cases, before a release
    run_evals.py --case T01-split-tasks        one case
    run_evals.py --holdout                     all held-out cases in maintenance/evals/holdout.json.
                                               The agent that writes a change never runs this.
    Options: --runtime claude|codex (repeat for both; default claude), --runs N (default 1),
             --max-cost USD (default 1.00), --fail-fast (stop at the first failed case),
             --dry-run (list the selected cases and the expected cost; no model calls), --keep (keep the temporary folder),
             --csv (add one row for each session to test-times.csv, with its cost and time; temporary, for issue #64)

The script finds the programs with CLAUDE_BIN and CODEX_BIN, or on the PATH.

Exit codes: 0 = all selected cases passed, 1 = a case failed or the run stopped, 2 = setup error.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import queue
import signal
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import threading
import time

ROOT = Path(__file__).resolve().parents[2]
SEED = ROOT / "maintenance" / "test-project"
CASES = ROOT / "maintenance" / "evals" / "cases.json"
HOLDOUT = ROOT / "maintenance" / "evals" / "holdout.json"
FIXTURES = ROOT / "maintenance" / "evals" / "fixtures"  # The files of one sample job, for a case with "add".
# The tests of this script set EVALS_RESULTS and EVALS_LAST_RUN, so that a test run never changes the real files.
RESULTS = Path(os.environ.get("EVALS_RESULTS") or ROOT / "maintenance" / "evals" / "results.jsonl")
LAST_RUN = Path(os.environ.get("EVALS_LAST_RUN") or ROOT / "maintenance" / "evals" / "last-run")
TEMP_PREFIX = "framework-evals-"
# A read of a skill file counts as a load: SKILL.md, a reference, or an asset. Examples:
#   cat .agents/skills/defects/SKILL.md      cat .agents/skills/docs-features/{references/feature-spec.md,assets/x.md}
SKILL_PATH = re.compile(r"skills/([a-z0-9-]+)/(?:SKILL\.md|references/|assets/|\{)")
# A shell command can read several skills at once: cat .agents/skills/{docs-tasks,defects}/SKILL.md
SKILL_GROUP = re.compile(r"skills/\{([a-z0-9,-]+)\}/SKILL\.md")
# After "cd .claude/skills", a command names the skill folders only: cat docs-features/SKILL.md
SKILL_RELATIVE = re.compile(r"(?<![\w./-])([a-z0-9-]+)/(?:SKILL\.md|references/|assets/)")
# A shell loop over skill names: for p in docs-tasks defects; do cat ".agents/skills/$p/SKILL.md"; done
SKILL_LOOP = re.compile(r"for (\w+) in ([a-z0-9 -]+);.*?skills/\$\{?\1\}?/", re.S)
PASS_RATE = 0.8
DEFAULT_SEVERITY = 2
STOP_WAIT_SECONDS = 30
MAX_TOOL_CALLS = 8
TIMEOUT_SECONDS = 900
STALL_SECONDS = 180
RESULT_TIMEOUT_SECONDS = 120
# With --csv, run_cases adds one row for each session to test-times.csv. maintenance/scripts/timing.py has the columns.
CSV_ROWS = False
SKILL_CASE_COST = 0.35  # The highest usual cost of a Claude Code session that stops early.
WORK_CASE_COST = 0.60  # The highest usual cost of a Claude Code session that does the full work.
AGENT_SKILLS = re.compile(r"^skills:\n((?:  - .+\n)+)", re.M)


# Read the cases and keep the ones that the arguments select.
def select_cases(args: argparse.Namespace, changed: list[str]) -> list[dict]:
    """Returns the cases to run, in the order of cases.json. --holdout returns all held-out cases."""
    if getattr(args, "holdout", False):
        return json.loads(HOLDOUT.read_text(encoding="utf-8"))["cases"]
    cases = json.loads(CASES.read_text(encoding="utf-8"))["cases"]
    if args.case:
        return [case for case in cases if case["id"] in args.case]
    if args.all:
        return cases
    return [case for case in cases if any(path.startswith(prefix) for path in changed for prefix in case["covers"])]


# List the files that changed since the base branch, with uncommitted and new files.
def changed_files(base: str) -> list[str]:
    """Returns repository-relative paths."""
    commands = (["git", "diff", "--name-only", f"{base}...HEAD"], ["git", "diff", "--name-only", "HEAD"],
                ["git", "ls-files", "--others", "--exclude-standard"])
    paths: set[str] = set()
    for command in commands:
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
        if result.returncode != 0:
            raise RuntimeError(f"{' '.join(command)}: {result.stderr.strip()}")
        paths.update(line for line in result.stdout.splitlines() if line)
    return sorted(paths)


# Copy the seed project and install the current skills and agents into the copy.
def build_project(folder: Path) -> None:
    """Copies the seed project, then installs the skills and the agent files with setup/install.py.
    The answers are in the seed project's .agents/setup.json."""
    shutil.copytree(SEED, folder, dirs_exist_ok=True)
    install = [sys.executable, "-I", str(ROOT / "setup" / "install.py"), "--project", str(folder), "--write"]
    result = subprocess.run(install, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"setup/install.py failed:\n{result.stdout}{result.stderr}")
    subprocess.run(["git", "init", "-q"], cwd=folder, check=True)


# Return the command that runs one prompt in a new headless session.
def session_command(runtime: str, program: str, case: dict) -> list[str]:
    """Claude Code: stream-json events, project settings only. Codex: JSON events, read-only sandbox.
    A case with a "result_check" must write files, so Codex gets a sandbox that can write in the project."""
    if runtime == "claude":
        command = [program, "-p", case["prompt"], "--output-format", "stream-json", "--verbose",
                   "--setting-sources", "project", "--permission-mode", "acceptEdits",
                   "--no-session-persistence"]
        return command + (["--agent", case["agent"]] if case.get("agent") else [])
    sandbox = "workspace-write" if case.get("result_check") else "read-only"
    return [program, "exec", "--json", "--skip-git-repo-check", "--sandbox", sandbox, case["prompt"]]


# Find the skills that one session loaded, from the tool calls in its event lines.
def loaded_skills(events: str, folder: Path | None = None) -> set[str]:
    """Reads tool inputs and commands only, not tool results, so a directory listing does not count as a load.
    A hand-off to a role agent adds the skills that the agent's Claude Code file preloads."""
    skills: set[str] = set()
    for line in events.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        for call in tool_calls(event):
            if call.get("name") == "Skill":
                skills.add(str(call.get("input", {}).get("skill", "")).split(":")[-1])
            if call.get("name") in ("Agent", "Task") and folder is not None:
                skills.update(agent_skills(folder, str(call.get("input", {}).get("subagent_type", ""))))
            text = json.dumps(call.get("input", call))
            skills.update(SKILL_PATH.findall(text))
            skills.update(name for group in SKILL_GROUP.findall(text) for name in group.split(","))
            skills.update(name for _, names in SKILL_LOOP.findall(text) for name in names.split())
            if re.search(r"cd [^;&|]*skills\b", text):
                skills.update(SKILL_RELATIVE.findall(text))
    skills.discard("")
    return skills


# Find the expected project files that one session read.
def read_files(events: str, expected: list[str]) -> set[str]:
    """A Read call, or a shell command that names the file, counts as a read.
    An edit of the file does not count. A command that writes to the file with ">" or ">>" does not count."""
    found: set[str] = set()
    for line in events.splitlines():
        for call in tool_calls(parse(line)):
            data = call.get("input") if isinstance(call.get("input"), dict) else {}
            if call.get("name") == "Read":
                text = str(data.get("file_path", ""))
            elif "command" in data:
                text = str(data.get("command", ""))
            else:
                continue
            found.update(path for path in expected if path in text and not re.search(r">>?\s*\S*" + re.escape(path), text))
    return found


# Return the skills that one role agent's Claude Code file preloads.
def agent_skills(folder: Path, agent: str) -> list[str]:
    """Reads the skills list in .claude/agents/<agent>.md. An unknown agent has no skills."""
    path = folder / ".claude" / "agents" / f"{agent}.md"
    match = AGENT_SKILLS.search(path.read_text(encoding="utf-8")) if agent and path.is_file() else None
    return [line.strip()[2:] for line in match.group(1).splitlines()] if match else []


# Return the tool calls in one event. Claude Code and Codex use different event shapes.
def tool_calls(event: dict) -> list[dict]:
    """Claude Code: assistant content items of type tool_use. Codex: command and file items."""
    message = event.get("message") if isinstance(event.get("message"), dict) else {}
    content = message.get("content") if isinstance(message.get("content"), list) else []
    calls = [item for item in content if isinstance(item, dict) and item.get("type") == "tool_use"]
    item = event.get("item") if isinstance(event.get("item"), dict) else {}
    if item.get("type") not in (None, "agent_message", "reasoning"):
        calls.append({"name": item.get("type"), "input": {key: item.get(key) for key in ("command", "path", "changes") if key in item}})
    return calls


# Return a fingerprint of the project files, to find a change by a read-only agent.
def fingerprint(folder: Path) -> str:
    """Hashes each file outside .git."""
    digest = hashlib.sha256()
    for path in sorted(p for p in folder.rglob("*") if p.is_file() and ".git" not in p.parts):
        digest.update(path.relative_to(folder).as_posix().encode())
        digest.update(path.read_bytes())
    return digest.hexdigest()


# Run one session, write each event line to the log file as it arrives, and stop a stuck session.
def run_session(command: list[str], folder: Path, log: Path, stop=None) -> tuple[str, str]:
    """Returns the events and an error text. The error is empty when the session ended normally,
    or when stop(events) returned True and the script stopped the session early."""
    errors = log.with_suffix(".err")
    with errors.open("w", encoding="utf-8") as error_file:
        process = subprocess.Popen(command, cwd=folder, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                   stderr=error_file, text=True)
    # Stop the session process when this function ends for any reason, also when the run is stopped.
    try:
        lines: queue.Queue = queue.Queue()
        threading.Thread(target=lambda: [lines.put(line) for line in process.stdout] + [lines.put(None)], daemon=True).start()
        events, error, started, early = [], "", time.monotonic(), False
        with log.open("w", encoding="utf-8") as output:
            while True:
                try:
                    line = lines.get(timeout=STALL_SECONDS)
                except queue.Empty:
                    error = f"stuck: no event for {STALL_SECONDS} s"
                    break
                if line is None:
                    break
                events.append(line)
                output.write(line)
                output.flush()
                if time.monotonic() - started > TIMEOUT_SECONDS:
                    error = f"timed out after {TIMEOUT_SECONDS} s"
                    break
                if stop is not None and stop("".join(events)):
                    early = True
                    break
            if early:
                stop_gently(process, lines, events, output)
        if error or early:
            process.kill()
        process.wait()
    finally:
        if process.poll() is None:
            process.kill()
            process.wait()
    if not error and not early and process.returncode:
        error = errors.read_text(encoding="utf-8").strip()[:200] or f"exit code {process.returncode}"
    return "".join(events), error


# Stop a session with SIGINT, and keep the events that it writes before it exits, such as its cost.
def stop_gently(process: subprocess.Popen, lines: queue.Queue, events: list[str], output) -> None:
    """Waits up to STOP_WAIT_SECONDS for the session to end."""
    process.send_signal(signal.SIGINT)
    deadline = time.monotonic() + STOP_WAIT_SECONDS
    while time.monotonic() < deadline:
        try:
            line = lines.get(timeout=max(deadline - time.monotonic(), 0.1))
        except queue.Empty:
            return
        if line is None:
            return
        events.append(line)
        output.write(line)
        output.flush()


# Run one case one time, and return what happened.
def run_once(runtime: str, program: str, case: dict, folder: Path, log: Path) -> dict:
    """Returns the loaded skills and the problems."""
    before = fingerprint(folder)
    events, error = run_session(session_command(runtime, program, case), folder, log, stop=stop_test(case, folder))
    skills = loaded_skills(events, folder)
    problems = [f"did not load {name}" for name in case.get("expect", []) if name not in skills]
    problems += [f"loaded {name}" for name in case.get("forbid", []) if name in skills]
    reads = read_files(events, case.get("expect_reads", []))
    problems += [f"did not read {path}" for path in case.get("expect_reads", []) if path not in reads]
    if case.get("files_unchanged") and fingerprint(folder) != before:
        problems.append("changed a file")
    problems += result_problems(case, folder)
    if error:
        problems.append(f"session error: {error}")
    return {"skills": sorted(skills), "problems": problems, "setup_error": bool(error), "cost": session_cost(events)}


# Run the result check of a case in the project folder, and return the problems.
def result_problems(case: dict, folder: Path) -> list[str]:
    """A case without "result_check" has no problems. The command must exit 0."""
    command = case.get("result_check")
    if not command:
        return []
    command = command.replace("{root}", shlex.quote(str(ROOT)))  # The path can have spaces.
    try:
        result = subprocess.run(command, shell=True, cwd=folder, capture_output=True, text=True,
                                check=False, timeout=RESULT_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        return [f"result check did not end in {RESULT_TIMEOUT_SECONDS} seconds"]
    if result.returncode == 0:
        return []
    output = (result.stdout + result.stderr).strip().splitlines()
    return [f"result check failed: {output[-1] if output else f'exit {result.returncode}'}"]


# Return the test that stops a session early, when the rest of the session cannot change the result.
def stop_test(case: dict, folder: Path):
    """Stops after MAX_TOOL_CALLS tool calls. A case without forbidden skills or a file check also stops
    when each expected skill has loaded and each expected file was read, or when a hand-off to a role
    agent starts. A read must come before the hand-off, so the result does not depend on whether the
    session's events include the tool calls of the role agent."""
    def stop(events: str) -> bool:
        calls = [call for line in events.splitlines() for call in tool_calls(parse(line))]
        if len(calls) >= case.get("max_tool_calls", MAX_TOOL_CALLS):
            return True
        if case.get("stop_on_pass"):
            # Check after a tool result, when the file is on the disk.
            last = parse(events.splitlines()[-1]) if events.strip() else {}
            return bool(calls) and last.get("type") != "assistant" and set(case.get("expect", [])) <= loaded_skills(events, folder) \
                and not result_problems(case, folder)
        if case.get("forbid") or case.get("files_unchanged") or case.get("result_check"):
            return False
        handed_off = any(call.get("name") in ("Agent", "Task") for call in calls)
        expected, reads = case.get("expect", []), case.get("expect_reads", [])
        if handed_off:
            return True
        done_reading = set(reads) <= read_files(events, reads)
        return bool(expected or reads) and done_reading and set(expected) <= loaded_skills(events, folder)
    return stop


# Read one event line. A line that is not JSON gives an empty event.
def parse(line: str) -> dict:
    try:
        event = json.loads(line)
    except json.JSONDecodeError:
        return {}
    return event if isinstance(event, dict) else {}


# Return the cost of one Claude Code session in US dollars. Codex does not report a cost.
def session_cost(events: str) -> float:
    return sum(float(parse(line).get("total_cost_usd") or 0) for line in events.splitlines())


# Delete the project files that the case lists in "remove", before the session starts.
def remove_case_files(case: dict, folder: Path) -> None:
    """A case removes files that would give the session the answer, such as the proof tests of planted weaknesses."""
    for relative in case.get("remove", []):
        target = folder / relative
        if target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()


# Copy the files of the case's sample job into the project, before the session starts.
def add_case_files(case: dict, folder: Path) -> None:
    if case.get("add"):
        shutil.copytree(FIXTURES / case["add"], folder, dirs_exist_ok=True)


# Put the project back to its first state. Each run starts from a clean copy, so one run cannot change the next.
def reset_project(folder: Path) -> None:
    """Rebuilds the temporary project."""
    shutil.rmtree(folder)
    folder.mkdir()
    build_project(folder)


# Run each selected case for each runtime, and record one result line for each.
def run_cases(cases: list[dict], runtimes: dict[str, str], runs: int, folder: Path, max_cost: float, fail_fast: bool) -> tuple[list[dict], str]:
    """Prints a line when each session starts and ends. Writes the events of each session to evals/last-run/.
    Returns the records and the reason the run stopped early, or an empty reason."""
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    records, cost = [], 0.0
    for runtime, program in runtimes.items():
        for case in cases:
            if runtime not in case.get("runtimes", ["claude", "codex"]):
                continue
            outcomes = []
            for number in range(1, runs + 1):
                reset_project(folder)
                remove_case_files(case, folder)
                add_case_files(case, folder)
                log = LAST_RUN / f"{runtime}-{case['id']}-{number}.jsonl"
                print(f"START {runtime:6} {case['id']:24} run {number}/{runs}  log: {shown(log)}", flush=True)
                started = time.monotonic()
                outcome = run_once(runtime, program, case, folder, log)
                if CSV_ROWS:
                    import timing
                    timing.add_row("evals", f"{runtime} {case['id']} run {number}", "no" if outcome["setup_error"] else "yes",
                                   "no" if outcome["problems"] else "yes", time.monotonic() - started, outcome["cost"])
                outcomes.append(outcome)
                cost += outcome["cost"]
                print(f"END   {runtime:6} {case['id']:24} run {number}/{runs}  ${outcome['cost']:.2f}  {'; '.join(outcome['problems']) or 'ok'}", flush=True)
                if outcome["setup_error"]:
                    return records, f"setup error in {case['id']}: {'; '.join(outcome['problems'])}"
                if cost >= max_cost:
                    return records, f"the cost reached ${cost:.2f}, the --max-cost limit"
            passed = sum(1 for outcome in outcomes if not outcome["problems"])
            record = {
                "date": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                "commit": commit, "runtime": runtime, "case": case["id"], "severity": case.get("severity", DEFAULT_SEVERITY),
                "runs": runs, "passed": passed,
                "result": "PASS" if passed / runs >= PASS_RATE else "FAIL",
                "problems": sorted({problem for outcome in outcomes for problem in outcome["problems"]}),
                "skills": sorted({skill for outcome in outcomes for skill in outcome["skills"]}),
            }
            records.append(record)
            print(f"{record['result']:5} {runtime:6} {case['id']:24} {passed}/{runs}  {'; '.join(record['problems'])}", flush=True)
            if fail_fast and record["result"] == "FAIL":
                return records, f"--fail-fast: {case['id']} failed"
    print(f"COST  ${cost:.2f} for the Claude Code sessions", flush=True)
    return records, ""


# Return the problems of the fields of one case: the files that it names, its severity, its check, and its limit.
def case_problems(case: dict, folder: Path) -> list[str]:
    problems = []
    for path in case.get("expect_reads", []):
        if not (folder / path).is_file():
            problems.append(f"{case['id']}: {path} is not in the project; add it to maintenance/test-project/")
    for path in case.get("remove", []):
        if not (folder / path).exists() or ".." in Path(path).parts or Path(path).is_absolute():
            problems.append(f"{case['id']}: remove {path} is not a path in the project")
    if "add" in case and case["add"] not in {path.name for path in FIXTURES.iterdir() if path.is_dir()}:
        problems.append(f"{case['id']}: add {case['add']} is not a folder in maintenance/evals/fixtures/")
    severity = case.get("severity", DEFAULT_SEVERITY)
    if type(severity) is not int or severity not in (1, 2, 3, 4):
        problems.append(f"{case['id']}: severity must be 1, 2, 3, or 4")
    if "result_check" in case and not (isinstance(case["result_check"], str) and case["result_check"].strip()):
        problems.append(f"{case['id']}: result_check must be a command")
    limit = case.get("max_tool_calls", MAX_TOOL_CALLS)
    if type(limit) is not int or limit < 1:
        problems.append(f"{case['id']}: max_tool_calls must be a whole number above 0")
    return problems


# Check the setup before any model call: the installed project, the agent files, and each program.
def check_setup(folder: Path, cases: list[dict], runtimes: dict[str, str]) -> list[str]:
    """Returns the problems. The check is free: it makes no model calls."""
    problems = []

    # Each runtime folder has the skills that setup/install.py recorded.
    record = json.loads((folder / ".agents" / "setup.json").read_text(encoding="utf-8"))
    skills = set(record.get("installed", {}).get("skills", []))
    for skills_folder in (folder / ".claude" / "skills", folder / ".agents" / "skills"):
        installed = {path.parent.name for path in skills_folder.glob("*/SKILL.md")}
        if installed != skills:
            problems.append(f"{skills_folder.relative_to(folder)}: {len(installed)} skills, expected {len(skills)}")

    # A case can test only an installed skill. Add the skill to the test project's answers.
    for case in cases:
        for name in case.get("expect", []) + case.get("forbid", []):
            if name not in skills:
                problems.append(f"{case['id']}: skill {name} is not installed; add it to maintenance/test-project/.agents/setup.json")

    # Each case has correct fields, and each file that it names is in the project.
    for case in cases:
        problems += case_problems(case, folder)

    # Each case with a role agent has the agent file, and each program starts.
    for case in cases:
        if case.get("agent") and not (folder / ".claude" / "agents" / f"{case['agent']}.md").is_file():
            problems.append(f"{case['id']}: no agent file for {case['agent']}")
    checks = {"claude": ["--version"], "codex": ["login", "status"]}
    for runtime, program in runtimes.items():
        result = subprocess.run([program, *checks[runtime]], capture_output=True, text=True, check=False, timeout=60)
        if result.returncode != 0:
            problems.append(f"{runtime}: '{' '.join(checks[runtime])}' failed: {(result.stderr or result.stdout).strip()[:150]}")
    return problems


# Return a path for the output: relative to the repository root when the path is in the repository.
def shown(path: Path) -> str:
    return str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)


# Delete the files of the previous run, so that no old log or project can change this run.
def clean_previous_run(temp_root: Path | None = None) -> list[Path]:
    """Empties evals/last-run/ and deletes each old temporary project. Keeps results.jsonl.
    Returns the paths that it deleted."""
    deleted = []
    if LAST_RUN.exists():
        shutil.rmtree(LAST_RUN)
        deleted.append(LAST_RUN)
    LAST_RUN.mkdir(parents=True)
    for folder in sorted(Path(temp_root or tempfile.gettempdir()).glob(f"{TEMP_PREFIX}*")):
        shutil.rmtree(folder, ignore_errors=True)
        deleted.append(folder)
    return deleted


# Turn a stop request (SIGTERM, as from kill) into a normal exit, so the cleanup in main() runs.
def exit_on_stop_request(number: int, frame: object) -> None:
    raise SystemExit(f"STOPPED by signal {number}")


# Find each requested program. A missing program is a setup error.
def find_programs(names: list[str]) -> dict[str, str]:
    """Uses CLAUDE_BIN or CODEX_BIN first, then the PATH."""
    programs = {}
    for name in names:
        program = os.environ.get(f"{name.upper()}_BIN") or shutil.which(name)
        if not program:
            raise RuntimeError(f"{name} is not installed. Install it, or set {name.upper()}_BIN to its full path.")
        programs[name] = program
    return programs


# Return the highest expected cost of a run. Codex sessions use the ChatGPT plan, so they add no cost.
def expected_cost(cases: list[dict], runtimes: list[str], runs: int) -> float:
    """A case that only checks the skills stops early. A case with a "result_check" does the full work."""
    if "claude" not in runtimes:
        return 0.0
    claude = [case for case in cases if "claude" in case.get("runtimes", ["claude", "codex"])]
    return runs * sum(WORK_CASE_COST if case.get("result_check") else SKILL_CASE_COST for case in claude)


# Read the arguments, select the cases, run them, and save the results.
def main() -> int:
    """Returns the exit code."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--changed", action="store_true")
    choice.add_argument("--all", action="store_true")
    choice.add_argument("--case", action="append")
    choice.add_argument("--holdout", action="store_true")
    parser.add_argument("--base", default="main")
    parser.add_argument("--runtime", action="append", choices=("claude", "codex"))
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--max-cost", type=float, default=1.00)
    parser.add_argument("--fail-fast", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--keep", action="store_true")
    parser.add_argument("--csv", action="store_true")
    args = parser.parse_args()
    if args.csv:
        global CSV_ROWS
        CSV_ROWS = True
        sys.path.insert(0, str(Path(__file__).resolve().parent))

    try:
        cases = select_cases(args, changed_files(args.base) if args.changed else [])
        if not cases:
            print("EVALS: no case covers the changed files. Nothing to run.")
            return 0
        if args.dry_run:
            for case in cases:
                print(f"SELECTED {case['id']}" if args.holdout else f"SELECTED {case['id']}: {case['prompt']}")
            print(f"COST up to ${expected_cost(cases, args.runtime or ['claude'], args.runs):.2f}, "
                  f"and the run stops at ${args.max_cost:.2f}. The owner's explicit request approves the run.")
            return 0
        runtimes = find_programs(args.runtime or ["claude"])
    except (RuntimeError, OSError, json.JSONDecodeError) as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 2

    # Build the temporary project, run the cases, and add the results to the history file.
    # Clean up the previous run first. Delete this run's temporary project at the end, also when the run is stopped.
    for path in clean_previous_run():
        print(f"CLEAN {path}", flush=True)
    signal.signal(signal.SIGTERM, exit_on_stop_request)
    folder = Path(tempfile.mkdtemp(prefix=TEMP_PREFIX))
    try:
        build_project(folder)
        problems = check_setup(folder, cases, runtimes)
        for problem in problems:
            print(f"SETUP {problem}", file=sys.stderr)
        if problems:
            return 2
        records, stopped = run_cases(cases, runtimes, args.runs, folder, args.max_cost, args.fail_fast)
    finally:
        if args.keep:
            print(f"KEPT {folder}")
        else:
            shutil.rmtree(folder, ignore_errors=True)
    with RESULTS.open("a", encoding="utf-8") as history:
        for record in records:
            history.write(json.dumps(record) + "\n")
    failed = sum(1 for record in records if record["result"] == "FAIL")
    for record in sorted((r for r in records if r["result"] == "FAIL"), key=lambda r: -r["severity"]):
        print(f"FAILED severity {record['severity']} {record['runtime']:6} {record['case']}: {'; '.join(record['problems'])}")
    if stopped:
        print(f"STOPPED {stopped}")
    print(f"EVALS: {len(records)} results; {failed} failed. History: {shown(RESULTS)}")
    return 1 if failed or stopped else 0


if __name__ == "__main__":
    sys.exit(main())
