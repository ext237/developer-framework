# DEMO-006-T01: Return the tasks of one owner as text

Adds a function that returns text lines.

**Status:** Ready
**Feature:** [DEMO-006-FEATURE.md](../DEMO-006-FEATURE.md)
**Type:** feature
**Covers:** DEMO-006-R01
**Automates:** DEMO-006-Q01
**Depends on:** None
**Estimate:** 20 min
**Tier:** t1. The task changes one small function.
**Patterns:** None.
**Ready check:** Review agent, 2026-12-17.

## Goal

The code can get the tasks of one owner as text lines.

## Requirements

**DEMO-006-R01** When the code calls `export_lines` with an owner, the system must return one line for each task of that owner. The line has the status, a colon, a space, and the title.

## Current state

- `src/tasklog/app.py`: `Task` has `title`, `owner`, and `status`. `TASKS` is the list of tasks. `add(title, owner)` adds an open task. `close(title)` closes a task.
- `src/tasklog/app.py`: `add()` is the function to copy for the style.

## Changes

- `src/tasklog/app.py`: add `export_lines(owner: str) -> list[str]`. It returns one line for each task in `TASKS` with this owner. Each line is the status, a colon, a space, and the title. [src: DEMO-006-R01]

## Data and examples

The code adds these tasks for Ana, in this order: "Send invoice", "Write report", "Book room". Then it closes "Send invoice".

`export_lines("ana")` returns:

```python
["open: Book room", "open: Write report", "closed: Send invoice"]
```

## Errors

- None. The function has no failure result. [src: new]

## Controls

**Access:** None. The function adds no request. The handlers check the user.
**Input:** None. The value comes from the session.
**Output:** None. The function shows no value.
**Data:** None. The fields are not Personal or Secret.
**Limits:** None. The task list is in memory.

## Acceptance tests

**Test file:** `tests/unit/test_export_lines.py`
**Run:** `python -m pytest tests/unit/test_export_lines.py`

1. `test_returns_one_line_for_one_task` (DEMO-006-Q01)
    - Kind: example
    - Given: Ana has one open task "Write report".
    - When: `export_lines("ana")`.
    - Then: the result is `["open: Write report"]`.

## Keep working

- `tests/unit/test_app.py`: all tests pass, with no change to the file.

## Not in this task

- A web page that shows the result. It is a different feature.

## Questions

None.
