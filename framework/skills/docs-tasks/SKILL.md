---
name: docs-tasks
description: Split an approved feature into small coding tasks, and write each task so that a developer or an agent can start coding from it. Use when planning the work for a feature, writing or reviewing a task document, or handing a task to a developer.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Task documents

**Goal:** a developer or an agent reads one task file and a few project files, then starts to code. They do not ask a question, and they do not guess.

A task is the "how" for one small part of a feature. The feature spec file is the "what". The task names the files, the functions, the data, and the test values.

## Layout

```text
docs/milestones/milestone-1/JAMES-004-field-history/
    JAMES-004-FEATURE.md
    JAMES-004-QA.md
    JAMES-004-TASKS.md                        Task map: one row per task, in order.
    tasks/
        JAMES-004-T01-field-change-table.md
        JAMES-004-T02-record-task-changes.md
```

1. **Task ID:** the feature ID, `T`, and a 2-digit number: `JAMES-004-T02`. Never reuse a number.
2. **File:** the task ID and a short lowercase description: `JAMES-004-T02-record-task-changes.md`.
3. **Status:** `Draft`, `Ready`, `In progress`, `Done`, or `Retired`.
4. **Done record:** at Done, the coordinator adds a header line. The line has the date, the commit, the changed lines of code and of tests, and the hand-back: `**Done record:** 2026-12-20, commit 3f9c2a1, 180 code lines, 95 test lines, .agents/runs/JAMES-004-T02/`. Then the coordinator runs the task checker with `--sync-map`.
    A Done task is a frozen record. Nobody changes it. The code, the tests, and the feature spec are the current facts. A later change is a new task. Read a Done task only for its names and its **Work log**.
    Update the task status and map as soon as work is completed. Record completed work in each affected open task. See "Keep the map in step" in [references/plan.md](references/plan.md).

## Task format contract

The task template and `check_tasks.py` are the canonical task format. Every task uses the mandatory core sections for identity, purpose, scope, requirements, acceptance criteria, dependencies, decisions, documentation, testing, completion evidence, and hand-back status.

Conditional sections are activated by the task's **Type**, the project's capabilities, and the files or requirements it changes. Examples include interface accessibility and patterns, security controls, compiled-language stubs, migrations, background processing, and deployment. A task must state `None.` with a reason when an applicable section has no content; it must not receive irrelevant technology-specific requirements.

Run validation when the task is written, before Ready, before handoff, and during normal framework checks. The validator must report the exact missing, invalid, contradictory, unsupported, or unknown section. Do not hand a task to a coder while its format validation fails.

## Always apply

Write each task map and task file with the `asd-ste100` skill. Load it before you write. Task files use its `agent` profile.

1. Make tasks only from an Approved feature spec that has QA cases. The `docs-features` skill has the rules.
   Make tasks only for a feature in the current milestone: the first milestone in the project spec with a feature that is not Done. A later feature gets no tasks.
   Before writing a task map or task file, apply `docs-software-design` and `docs-gui-design`. Each required design must be Approved or Done. Record why a design is not needed. Do not plan tasks while a required design is Draft.
2. When a requirement needs an owner decision, follow [the scope-gap procedure](references/plan.md#scope-gaps). Keep the affected task Draft.
3. Read the code before you plan. When no code exists, use [the first task map procedure](references/plan.md#first-task-map).
4. Write the task map first. A person approves the map before you write the task files.
   Account for each required screen and its behavior in the task plan. Name the owner and dependencies of a shared screen.
   Start each feature after its prerequisite features are Done and available. See [references/plan.md](references/plan.md).
5. Write a task file only when you know its details. Write 3 task files or fewer ahead of the code.
    One exception: when the tasks of one feature share one contract, write their task files in one batch.
6. Each task gives one result that a test can show. Write 1 to 4 acceptance tests, with exact values.
    Write the test code with the task file, in the same pass, and commit them together. Then the tests are protected: the developer does not change them. See "Acceptance tests" in [references/write.md](references/write.md).
7. Split by testable result. When comparable work supports an estimate, aim for 60 minutes or less.
    Low-risk work can be one task of up to 1 day. Low risk: the change stays in one component, adds no contract, and has no `[security]` requirement.
8. Copy the requirement text into the task. A section number alone is not enough.
9. Make the contract decisions in the task: public names, paths, stored data, errors that the user sees, and controls. Put each decision you cannot make under **Questions**.
    Leave local choices to the developer: private names, helpers, internal types, and handling of bad input. See [references/write.md](references/write.md) rule 4.
    Write each control with exact values. Never write a general reminder, such as "follow security best practices".
10. Do not repeat project rules in each task. Rules for test data, evidence, and commits go in `AGENTS.md`.
11. A task is Ready only after the ready check passes. The developer does not start a Draft task.
12. When the code differs from a task, update the next tasks before you write more.
13. Before a session ends with a task not done, add a row to its **Work log**. Write the date, what you tried, the result, and the next step. Also add a row for each approach that failed.
14. Read the **Work log** before you start work on a task. Do not try a failed approach again without a new reason.
15. Give each task a model tier, `t0` to `t4`. A task that covers a `[security]` requirement is `t3` or `t4`. See [references/tiers.md](references/tiers.md).
    Write the task for the model of its tier. There is no word limit. The ready check on the task's own tier is the measure.
16. You own the ripple. Your change can affect other files: a task ID, a requirement, the task map, or a status. Update each affected file in the same change. Run the checkers before you hand back the work.
    The ripple goes downstream only: tasks, tests, and code. An Approved feature spec or task map changes only through [the scope-gap procedure](references/plan.md#scope-gaps), with the owner's approval.
    Change **Status**, **Covers**, and **Tier** in the task file only. The checker's `--sync-map` option copies them into the task map. See "Keep the map in step" in [references/plan.md](references/plan.md).
17. A task that covers a `[security]` requirement or has an `S` ID has a `property` test. A `t3` or `t4` task has an **Invariants:** line, and a `property` test for each rule on that line. See "Acceptance tests" in [references/write.md](references/write.md).

## Read more only when needed

| Task | Read | Template |
| --- | --- | --- |
| Split a feature into tasks, and write the task map | [references/plan.md](references/plan.md) | [assets/TASKS-template.md](assets/TASKS-template.md) |
| Write one task file | [references/write.md](references/write.md) | [assets/task-template.md](assets/task-template.md) |
| Write a native app task | [Native app example](references/native-task.md) | [assets/task-template.md](assets/task-template.md) |
| Choose the model tier of a task, or run a `t0` task | [references/tiers.md](references/tiers.md) | |
| Run the ready check, or review a task | [references/ready.md](references/ready.md) | |
| Find the tasks that can run at the same time | [references/plan.md](references/plan.md) | |
| See a failed task and the same task rewritten | [references/example.md](references/example.md) | |

## Hand a task to a developer

Give the developer the task file path. Tell the developer to satisfy its acceptance tests and change only the files in **Changes**. The developer does not change the acceptance test file. Run tests when the owner requests them and at the end of the milestone.

Add this line to the project's `AGENTS.md`:

> Task files are in `docs/milestones/milestone-<number>/<ID>-<description>/tasks/`. Start only a Ready task. When the task is wrong or not complete, stop and report it.

## Check the tasks

Run the document check. It runs this checker and the writing check with the `agent` profile on task files. Run it on the files that you created or changed, before you hand back the work. Fix each failure in those files.

```sh
python3 -I .agents/skills/docs-repository/scripts/check_docs.py --root . <changed files>
```

To run only the task checker:

```sh
python3 -I .agents/skills/docs-tasks/scripts/check_tasks.py docs --root .
```

The checker finds missing sections, tests without values, paths that do not exist, vague words, text copied into many tasks, and requirements with no task.
It also finds a missing or wrong **Tier:**, and a `[security]` task below `t3`.
It checks the **Type:** lines, the **Controls** lines, the **Run:** line, the test kinds, the **Patterns:** IDs, and the **Done record:**.
Add `--since <commit>` to fail each task that was Done at that commit and changed after it.
Add `--sync-map` to copy **Status**, **Covers**, and **Tier** from each task file into its map row before the checks.
Exit 0 means no failures. Exit 1 means failures. Exit 2 means no `features` folder.
