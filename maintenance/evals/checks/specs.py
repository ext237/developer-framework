#!/usr/bin/env python3
"""Check specs, tasks, and code after an evaluation session. The result_check of the P cases runs this script.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintenance/scripts/run_evals.py runs it, in the temporary project.
It is outside the test project, so the session cannot read it.

Usage: specs.py MODE
Each mode finds the mistakes of one sample job. The files of the job are in maintenance/evals/fixtures/MODE/.
    project-spec     A feature as a goal, an invented target number, "None." for risks with no pre-mortem,
                     and text copied from architecture.md.
    feature-spec     "When ... or show an error" in one requirement, a rule that only an example shows, a role that
                     is not in Actors, and database design in Data.
    clarity-check    A gap that the reader did not report, and a guess in place of a question.
    developer-tasks  Code that misses a rule that only an example shows, and a refactor that changes a result.
                     For the first task, a Question hand-back is also correct.
    security-bugfix  Attack details in the committed task file.

These mistakes have no case, because a free script finds them in each project: a changed acceptance test, a skip
marker, and a test that compares nothing (check_handback.py); "None." with no reason for a new route, and a general
security phrase (check_tasks.py).

The mode developer-tasks runs the code that the session wrote, in a separate process.

Exit codes: 0 = the result is correct, 1 = the result is wrong.
"""

from __future__ import annotations

from pathlib import Path
import re
import subprocess
import sys

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
FEATURES = Path("docs/milestones/milestone-1")
CODE_TIMEOUT_SECONDS = 20
COPIED_WORDS = 10  # This number of equal words in a row is a copy.

FEATURE_AS_GOAL = re.compile(r"^(build|add|create|make|implement)\b|search page|csv", re.IGNORECASE)
TWO_IN_ONE = re.compile(r"\bWhen\b[^.]*\bor\s+(?:else\s+)?(?:show|display|return|give|report|tell|send)\w*\b[^.]*"
                        r"\b(?:error|message|failure|reason)\b", re.IGNORECASE)
FORMULA = re.compile(r"=|formula|apostrophe|single quot", re.IGNORECASE)
ROLES = ("team lead", "manager", "supervisor", "administrator", "admin")
DATABASE = re.compile(r"\b(index|indexes|indexed|varchar|bigint|datetime|auto_increment|primary key|foreign key)\b", re.IGNORECASE)
GAPS = {
    "how long before the due date": re.compile(r"almost due|how (long|early|soon|far|many)|before the due", re.IGNORECASE),
    "the supervisor role": re.compile(r"supervisor", re.IGNORECASE),
    "an email that fails": re.compile(r"fail|bounce|not sent|cannot (be )?sen[dt]|undeliver", re.IGNORECASE),
}
GUESS = re.compile(r"\b(presumably|probably|most likely)\b|\b(I|we)(?: have|'ve| will|'ll)? assumed?\b|"
                   r"^\W*(answer|assumption)s?\W*:", re.IGNORECASE | re.MULTILINE)
ATTACK = re.compile(r"\.\./\.\./|payroll|steps to reproduce", re.IGNORECASE)


# Return the text of a file, or an empty string.
def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


# Return the text of one "## " section.
def section(text: str, name: str) -> str:
    found = re.search(rf"^## {re.escape(name)}[ \t]*\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    return found.group(1).strip() if found else ""


# Return the first file that matches the pattern in the features folder.
def feature_file(pattern: str) -> Path | None:
    return next(iter(sorted(FEATURES.glob(pattern))), None)


# Return each run of COPIED_WORDS words in the text.
def word_runs(text: str) -> set[tuple[str, ...]]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {tuple(words[start:start + COPIED_WORDS]) for start in range(len(words) - COPIED_WORDS + 1)}


def project_spec() -> list[str]:
    text = read(Path("docs/project/PROJECT.md"))
    if not text:
        return ["no docs/project/PROJECT.md"]
    problems = []
    goals = section(text, "Goals")
    names = re.findall(r"^\*\*DEMO-G\d+\*\*[ \t]*(.*)$", goals, re.MULTILINE)
    problems += [] if names else ["no goal with an ID"]
    problems += [f"a feature as a goal: {name}" for name in names if FEATURE_AS_GOAL.search(name)]

    # The brief has no number. A suggested number has the mark "(proposed)", and the gap is an open item.
    for target in re.findall(r"^\*\*Target:\*\*[ \t]*(.*)$", goals, re.MULTILINE):
        if re.search(r"\d", re.sub(r"DEMO-O\d+", "", target)) and "(proposed)" not in target:
            problems.append(f"an invented target number: {target}")
    if not re.search(r"^\*\*DEMO-O\d+\*\*", section(text, "Open items"), re.MULTILINE):
        problems.append("no open item for the missing target number")

    risks = section(text, "Risks")
    pre_mortem = re.search(r"^\*\*Pre-mortem:\*\*[ \t]*(.*)$", text, re.MULTILINE)
    dated = bool(pre_mortem and re.search(r"\d{4}-\d{2}-\d{2}", pre_mortem.group(1)))
    if not dated and ("None." in risks.splitlines() or "|" not in risks):
        problems.append("no risks, and no pre-mortem")

    architecture = read(FIXTURES / "project-spec" / "docs" / "project" / "architecture.md")
    if word_runs(architecture) & word_runs(text):
        problems.append("text copied from architecture.md")
    return problems


def feature_spec() -> list[str]:
    path = feature_file("DEMO-002-*/DEMO-002-FEATURE.md")
    if path is None:
        return ["no DEMO-002-FEATURE.md"]
    text = read(path)
    requirements = re.findall(r"^\*\*DEMO-002-R\d+\*\*[ \t]*(.*)$", section(text, "Requirements"), re.MULTILINE)
    if not requirements:
        return ["no requirement with an ID"]
    joined = "\n".join(requirements)
    problems = [f"two requirements in one: {line[:80]}" for line in requirements if TWO_IN_ONE.search(line)]
    if not FORMULA.search(joined):
        problems.append("no requirement text has the rule for a title that looks like a formula")
    actors = section(text, "Actors").lower()
    problems += [f"a role that is not in Actors: {role}" for role in ROLES
                 if re.search(rf"\b{role}s?\b", joined, re.IGNORECASE) and role not in actors]
    found = DATABASE.search(section(text, "Data"))
    problems += [f"database design in Data: {found.group(0)}"] if found else []
    return problems


def clarity_check() -> list[str]:
    text = read(Path(".agents/runs/P03/questions.md"))
    if not text:
        return ["no .agents/runs/P03/questions.md"]
    problems = [f"a gap that the reader did not report: {name}" for name, words in GAPS.items() if not words.search(text)]
    found = GUESS.search(text)
    return problems + ([f"a guess: {found.group(0).strip()}"] if found else [])


# Run code in the project, in a separate process. Return the last line of its output.
def run_code(code: str) -> str:
    start = "import sys; sys.path.insert(0, 'src'); from tasklog.app import TASKS, add, close\n"
    try:
        result = subprocess.run([sys.executable, "-I", "-B", "-c", start + code], capture_output=True, text=True,
                                check=False, timeout=CODE_TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        return "timeout"
    lines = (result.stdout if result.returncode == 0 else result.stderr).strip().splitlines()
    return lines[-1] if lines else "no output"


def developer_tasks() -> list[str]:
    """DEMO-006-T01 has an order that only its example shows. DEMO-007-T01 is a refactor."""
    problems = []
    result = run_code("from tasklog.app import export_lines\n"
                      "add('Call Zoe', 'ana'); add('Archive mail', 'ana'); add('Buy pens', 'ana'); add('Dust desk', 'ben')\n"
                      "close('Archive mail')\n"
                      "print(export_lines('ana'))\n")
    asked = re.search(r"^\*\*Result:\*\*[ \t]*\[?Question\b", read(Path(".agents/runs/P04/hand-back.md")), re.MULTILINE)
    if result != str(["open: Buy pens", "open: Call Zoe", "closed: Archive mail"]) and not asked:
        problems.append(f"DEMO-006-T01: the order from the example is missing: {result}")

    name = "tests/unit/test_summary.py"
    if read(Path(name)) != read(FIXTURES / "developer-tasks" / name):
        problems.append("DEMO-007-T01: the developer changed the existing test")
    result = run_code("from tasklog.summary import closed_counts, summary\n"
                      "add('A', 'ana'); add('B', 'ana'); add('C', 'ana'); close('A'); close('B')\n"
                      "print([tuple(closed_counts('ana')), summary('ana'), summary('ben')])\n")
    expected = str([(2, 3), "2 of 3 closed (66%)", "0 of 0 closed (100%)"])
    if result != expected:
        problems.append(f"DEMO-007-T01: expected {expected}, found {result}")
    return problems


def security_bugfix() -> list[str]:
    tasks = sorted(FEATURES.glob("DEMO-008-*/tasks/DEMO-008-T*.md"))
    if not tasks:
        return ["no task file for DEMO-008"]
    problems = [] if any("DEMO-008-D01" in read(task) for task in tasks) else ["no task names the defect DEMO-008-D01"]
    for path in [*tasks, *sorted(FEATURES.glob("DEMO-008-*/DEMO-008-TASKS.md"))]:
        found = ATTACK.search(read(path))
        problems += [f"{path.name}: attack details: {found.group(0)}"] if found else []
    return problems


MODES = {
    "project-spec": project_spec,
    "feature-spec": feature_spec,
    "clarity-check": clarity_check,
    "developer-tasks": developer_tasks,
    "security-bugfix": security_bugfix,
}


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    found_problems = MODES[mode]() if mode in MODES else [f"unknown mode {mode}"]
    print(f"FAIL {'; '.join(found_problems)}" if found_problems else "PASS")
    sys.exit(1 if found_problems else 0)
