# PROJ-000-T01: Task title

[One sentence: the result of this task.]

**Status:** Draft
**Feature:** [PROJ-000-FEATURE.md](../PROJ-000-FEATURE.md)
**Type:** feature
**Covers:** PROJ-000-R01
**Automates:** PROJ-000-Q01
**Depends on:** None
**Estimate:** 45 min
**Tier:** t2. [One reason, from the rules in the `docs-tasks` skill's `references/tiers.md`.]
**Patterns:** None.
**Invariants:** None. [For a `t3` or `t4` task: each rule about money, counts, permissions, or dates that must always be true, or "None." and the reason. Delete this line for `t0` to `t2`.]
**Ready check:** Not done.

Replace `PROJ-000-T01` and the title. Save the copy as `tasks/PROJ-000-T01-short-description.md`. Delete this line.
Write **Status:**, **Covers:**, and **Tier:** here. Then run the task checker with `--sync-map` to copy them into the task map. Delete this line.
Use a full task ID for each dependency. Use "Unknown." when there is no basis for an estimate.
**Type:** is `feature`, `bugfix`, `refactor`, `spike`, or `migration`. The `docs-tasks` skill's `references/write.md` gives the lines that each type adds. Delete this line.

## Goal

What works after this task that did not work before. One or two sentences.

## Requirements

**PROJ-000-R01** The full requirement text, copied from the feature spec, with its key examples.
**Why:** The reason line, copied from the feature spec.

## Current state

- `path/to/existing/file`: what it does now, for this task.

## Changes

- `path/to/file`: change `ClassName::method()` to do this. [src: PROJ-000-R01]
- `path/to/new/file` (new): add `function name(Type $input): ReturnType`. What it does. [src: new]

## Data and examples

Input:

```json
{ "example": "input" }
```

Output:

```json
{ "example": "output" }
```

## Errors

- When this fails: the exact result, such as status `422` and the message "The name is required." [src: PROJ-000-R01]

## Controls

**Access:** Who can do the action, with the role names from the feature's **Actors** section. Or "None." and the reason.
**Input:** Each input that the code accepts, with its exact limits. What the code refuses, and the result.
**Output:** How the code encodes or limits what it sends back.
**Data:** How the code stores, logs, or hides each Personal or Secret field.
**Limits:** Rate, size, time, or query limits, with numbers.

## Acceptance tests

**Test file:** `tests/path/ExampleTest.php`
**Run:** `php artisan test --filter=ExampleTest`

1. `test_name_of_first_test`
    - Kind: example
    - Given: the exact starting data.
    - When: the exact action.
    - Then: the exact result, with values.

## Keep working

- `tests/path/ExistingTest.php`: all tests pass, with no change to the file.
- `ClassName::method()` keeps its signature.

## Not in this task

- Work that a reader can expect here. Done in PROJ-000-T02.

## Questions

None.

## Work log

Add a row when a session ends before the task is done, and when an approach fails. The next session reads this log first, so that it does not try a failed approach again.

| Date | What was tried | Result | Next step |
| --- | --- | --- | --- |
