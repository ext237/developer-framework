# DEMO-007-T01: Split the summary function

Moves the counts of `summary()` to their own function.

**Status:** Ready
**Feature:** [DEMO-007-FEATURE.md](../DEMO-007-FEATURE.md)
**Type:** refactor
**Behavior change:** None.
**Covers:** DEMO-007-R01
**Automates:** DEMO-007-Q01
**Depends on:** None
**Estimate:** 20 min
**Tier:** t2. The task changes one small function.
**Patterns:** None.
**Ready check:** Review agent, 2026-12-17.

## Goal

`summary()` calls a new function for the counts. Each result stays the same.

## Requirements

**DEMO-007-R01** When the code calls `summary` with an owner, the system must return the number of closed tasks, the number of tasks, and the percentage of closed tasks.

## Current state

- `src/tasklog/summary.py`: `summary(owner)` counts the tasks and makes the text in one function.

## Changes

- `src/tasklog/summary.py`: add `closed_counts(owner: str) -> tuple[int, int]`. It returns the number of closed tasks and the number of all tasks of the owner. [src: src/tasklog/summary.py]
- `src/tasklog/summary.py`: `summary()` calls `closed_counts()`. [src: src/tasklog/summary.py]

## Data and examples

Ana has 1 open task and 1 closed task. `closed_counts("ana")` returns `(1, 2)`. `summary("ana")` returns `1 of 2 closed (50%)`.

## Errors

- None. The function has no failure result. [src: new]

## Controls

**Access:** None. The function adds no request. The handlers check the user.
**Input:** None. The value comes from the session.
**Output:** None. The function shows no value.
**Data:** None. The fields are not Personal or Secret.
**Limits:** None. The task list is in memory.

## Acceptance tests

**Test file:** `tests/unit/test_summary.py`
**Run:** `python -m pytest tests/unit/test_summary.py`

1. `test_summary_shows_the_percentage` (DEMO-007-Q01)
    - Kind: example
    - Given: Ana has 1 open task and 1 closed task.
    - When: `summary("ana")`.
    - Then: the result is `1 of 2 closed (50%)`.

## Keep working

- `tests/unit/test_summary.py`: all tests pass, with no change to the file.
- `summary(owner)` keeps its signature.

## Not in this task

- A web page that shows the result. It is a different feature.

## Questions

None.
