# Plan the tasks

**Goal:** a list of small tasks, in order, that build the whole feature. Each task gives a result that a test can show.

Copy [../assets/TASKS-template.md](../assets/TASKS-template.md) to `<feature ID>-TASKS.md` in the feature folder.

## Before you plan

1. Read the feature spec, the QA cases, and the SEC cases of the feature.
2. Find each requirement that has no exact value: a field name, a limit, a message, or a permission. Add an open item to the feature spec for each. Do not plan around a gap.
3. Read the code that the feature touches. Find the models, services, routes, screens, and tests that exist now.
4. Write down the project facts that the tasks use: the folders, the test command, and the names of base classes.

## Split the feature

1. Plan by slice, in the order of the feature spec's **Slices** list. Make the first task of each slice the thinnest path of that slice that works from end to end. For example: save one change, and read it back.
2. Make each next task add one result to that path. For example: a second field type, an error case, or a screen.
3. Each task gives one result that a test can show. Examples: a route answers, a row is saved, a screen shows a value.
4. A task with no test of its own is not a task. Merge it into the task that uses it.
5. Aim for 60 minutes of human coding. A developer who knows the project does the estimate.
6. Split a task that is larger. Split by result, such as "the success path" and "the error path". Do not split by layer.
7. Give each task 1 to 4 acceptance tests.
    When a small part of a task can be `t0` or `t1`, such as stubs or test data, make the part its own task. Keep each part that needs a stronger tier in one task.
8. When a feature needs more than 15 tasks, split the feature in the feature spec.
9. Each requirement goes in one or more tasks. Each task covers one or more requirements.
10. Put each task after the tasks that it uses.

## Write the map

1. Write one row for each task: ID, slice, title, result, covers, depends on, estimate, tier, and status.
    Choose the tier with [tiers.md](tiers.md). Write the plan on a `t3` model.
2. Write the result as a test result: "`GET /tasks/7/history` returns the 2 changes." Not: "History endpoint."
3. Under **Not in this feature**, list the work that a reader can expect, but that the feature does not include.
4. Ask a person to approve the map. Record the name and the date on the `**Approved by:**` line.
5. After approval, write the task files. Use [write.md](write.md).

## Write the task files in steps

A task file must give exact names and paths. Those names come from the code of the tasks before it.

1. Write the files for the first tasks, 3 or fewer.
2. When a task is Done, read its code. Then write the next task file.
3. When the code differs from the map, update the map and the later task files. Record the reason in **Changes**.
4. Do not write all the task files at the start. Files written too early hold guesses, and a developer cannot code from guesses.
5. Write the acceptance test code with each task file, and commit them together. See "Acceptance tests" in [write.md](write.md).

## Tasks that can run at the same time

The script finds the Ready and In progress tasks that can run at the same time. Two tasks can when neither depends on the other, and their **Changes** and **Keep working** sections share no file. It uses no model calls.

```sh
python3 -I .agents/skills/docs-tasks/scripts/parallel_tasks.py docs/features/<feature folder>
```

Do not write a "parallel" mark in the map. The script reads the facts from **Depends on**, **Changes**, and **Keep working**. Parallel runs use more tokens at the same time, so the owner chooses to run them at the same time or one at a time.

## Size of the change

The hand-back checker prints the changed lines of code and of tests for each Done task. The coordinator copies them into the task's **Done record:** line. A change of more than 400 lines of code, tests not counted, gets a size flag. A reviewer reads a large change less well. Two size flags on one feature mean that the plan made the tasks too large. Then record a Specification lesson with the `team-workflow` skill's `references/lessons.md`.
