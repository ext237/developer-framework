#!/usr/bin/env python3
"""Owner gate: Claude runs no test, check, commit, push, or merge unless the owner's last message asks for it.

UserPromptSubmit  Records the words of the owner's last message for the session.
PreToolUse Bash   Blocks a test or check command unless the last message asks for one: it says "test", or such as "run the checks".
                  A git command that names a test file, such as "git add tests/test_app.py", is not a test run.
                  Blocks a commit, a push, or a PR merge unless the last message says "commit", "push", or "merge".
                  Blocks a branch delete on GitHub unless the last message asks for a push, or asks to delete
                  a branch, such as "delete the branch".
                  A negation just before the ask cancels it: "don't run the tests". The gate reads the whole
                  command text, so a command that only contains such words is blocked too.
                  A short approval, such as "yes" or "2", is an answer to Claude's last message. The gate then
                  reads that message too, so "yes" to "Can I merge the branch?" asks for the merge.

This hook is only for the developer-framework repository. Setup never copies it into a project.
.claude/settings.json of the repository starts it, so each person who works on the repository gets it.
It writes nothing outside the repository. Its state is in .claude/hooks/state/owner-gate/, which Git ignores.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys

# The repository root is two folders above this file: maintenance/hooks/owner_gate.py.
STATE = Path(__file__).resolve().parents[2] / ".claude" / "hooks" / "state" / "owner-gate"

# Commands that run a test or a check.
TEST_COMMAND = re.compile(
    r"maintenance/tests/|\btest_\w+\.py\b|\bcheck_\w+\.py\b|\brun_checks\.py\b|\bproject_pass\.py\b|"
    r"\bmerge_checks\.py\b|\brun_evals\.py\b|\bbundle_skills\.py\b|\bunittest\b|\bpytest\b|\bnpm (?:run )?test\b"
)
# A heredoc body, such as a commit message. It is text, not a command.
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n.*?\n\s*\2\s*(?:\n|$)", re.DOTALL)
# The operators that split a command line into separate commands.
SEGMENT_SPLIT = re.compile(r"&&|\|\||[;|\n]")
# A variable before the command, such as "FOO=1 git add".
ENV_PREFIX = re.compile(r"^(?:\w+=\S*\s+)*")


# Return True when one command in the line runs a test or a check. A git command only names a file, so it does not.
def runs_test(command: str) -> bool:
    for segment in SEGMENT_SPLIT.split(HEREDOC.sub("\n", command)):
        words = ENV_PREFIX.sub("", segment.strip()).lstrip("( ").split()
        if words and words[0] == "git":
            continue
        if TEST_COMMAND.search(segment):
            return True
    return False


# An ask: the word "test" alone, as AGENTS.md tells the owner ("test and merge"), or a verb and its object,
# such as "run the checks".
TEST_ASK = re.compile(r"\btest(?:s|ing)?\b|\b(?:run|re-?run|execute|start|do)\b[^.?!\n]{0,40}?\bchecks?\b",
                      re.IGNORECASE)

# Commands that change Git history or GitHub.
GIT_COMMAND = re.compile(r"\bgit\s+(?:-\S+\s+)*(?:commit|push)\b|\bgh\s+pr\s+merge\b")
GIT_ASK = re.compile(r"\b(?:commit|push|merge)\b", re.IGNORECASE)
# A negation just before the ask cancels it: "don't run the tests", "no commit".
NEGATION = re.compile(r"\b(?:don'?t|do not|no|not|never|stop|skip|without|hold off|avoid)\b[^.?!\n]{0,25}$",
                      re.IGNORECASE)

# A branch delete on GitHub: "git push origin --delete <branch>" or "git push origin :<branch>".
BRANCH_DELETE_COMMAND = re.compile(r"\bgit\s+push\b[^;&|\n]*(?:\s--delete\b|\s-d\b|\s:\S+)")
BRANCH_DELETE_ASK = re.compile(
    r"\b(?:delete|remove)\b[^.?!\n]{0,40}?\bbranch(?:es)?\b|\bbranch(?:es)?\b[^.?!\n]{0,40}?\b(?:delete|remove)\b",
    re.IGNORECASE)

# A short approval of Claude's last question: "yes", "2", "option 2", "go ahead". "ok" is not an approval.
APPROVAL = re.compile(
    r"^\s*(?:yes|yep|yeah|y|sure|go|go ahead|do it|please do|approved|i agree|let'?s do (?:it|that)|"
    r"(?:option\s*)?\d+)\b[\s.!,]*(?:please)?[\s.!]*$",
    re.IGNORECASE)
TAIL_BYTES = 2_000_000


# Return the text of Claude's last message in the session transcript, or "" when there is none.
def last_assistant_text(transcript_path: str) -> str:
    try:
        with open(transcript_path, "rb") as handle:
            handle.seek(0, 2)
            handle.seek(max(0, handle.tell() - TAIL_BYTES))
            lines = handle.read().decode("utf-8", errors="replace").splitlines()
    except (OSError, TypeError):
        return ""

    # Read from the end, and return the first assistant entry with text.
    for line in reversed(lines):
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if entry.get("type") != "assistant":
            continue
        content = (entry.get("message") or {}).get("content")
        if isinstance(content, str):
            texts = [content]
        else:
            texts = [part.get("text", "") for part in content or [] if isinstance(part, dict) and part.get("type") == "text"]
        text = "\n".join(t for t in texts if t)
        if text:
            return text
    return ""


# Return True when the message asks for it, and no negation comes just before the ask.
def asked(pattern: re.Pattern, prompt: str) -> bool:
    return any(not NEGATION.search(prompt[:match.start()]) for match in pattern.finditer(prompt))


# The file that holds the owner's last message for this session.
def prompt_file(event: dict) -> Path:
    session = re.sub(r"[^\w-]", "_", str(event.get("session_id") or "default"))
    return STATE / f"{session}.txt"


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return 0
    name = event.get("hook_event_name", "")

    # Record the owner's last message.
    if name == "UserPromptSubmit":
        STATE.mkdir(parents=True, exist_ok=True)
        prompt = str(event.get("prompt") or "")

        # A reply to Claude's question approves the action that the question named, unless the reply says no.
        last = last_assistant_text(str(event.get("transcript_path") or ""))
        asked_question = last.rstrip().endswith("?")
        says_no = re.search(r"\b(?:no|don'?t|do not|not|never|stop|wait|hold off)\b", prompt, re.IGNORECASE)
        if APPROVAL.match(prompt) or (asked_question and not says_no and not prompt.rstrip().endswith("?")):
            prompt = prompt + "\n" + last
        prompt_file(event).write_text(prompt, encoding="utf-8")
        return 0

    # Block a test, a check, or a Git change that the owner did not ask for.
    if name != "PreToolUse" or event.get("tool_name") != "Bash":
        return 0
    command = str((event.get("tool_input") or {}).get("command") or "")
    try:
        prompt = prompt_file(event).read_text(encoding="utf-8")
    except OSError:
        prompt = ""
    if runs_test(command) and not asked(TEST_ASK, prompt):
        print("BLOCKED: the owner did not ask for a test or a check. Do not run it, and do not run it another way. "
              "Finish the requested work, report it, and stop.", file=sys.stderr)
        return 2
    # A branch delete needs only "delete the branch". The command must do no other commit, push, or merge.
    only_branch_delete = (BRANCH_DELETE_COMMAND.search(command) is not None
                          and len(GIT_COMMAND.findall(command)) == len(BRANCH_DELETE_COMMAND.findall(command)))
    git_asked = asked(GIT_ASK, prompt) or (only_branch_delete and asked(BRANCH_DELETE_ASK, prompt))
    if GIT_COMMAND.search(command) and not git_asked:
        print("BLOCKED: the owner did not ask for a commit, a push, or a merge. Do not do it another way. "
              "Report the work, and stop.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
