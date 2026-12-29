# Plan the tasks

**Goal:** a list of small tasks, in order, that build the whole feature. Each task gives a result that a test can show.

Copy [../assets/TASKS-template.md](../assets/TASKS-template.md) to `<feature ID>-TASKS.md` in the feature folder.

## First task map

1. Check the test toolchain with the `preflight` skill before you write the first task map. Follow the missing-tool and installation rules.
2. When no code exists, plan the targets, allowed dependencies, test entry points, and ownership of shared state on `t3`.
3. Record planned structure in a decision record. The owner approves choices that are hard to change. Record the actual structure in `docs/project/architecture.md` when the scaffold exists.
4. When no runnable target exists, plan a first task that creates the targets and a test target. Give the task a smoke test for a working entry point.
5. Use "None. New project." in **Current state** only for the first scaffold task with no earlier task dependency. Name the scaffold files in later tasks.

## Before you plan

1. Read the feature spec, the QA cases, and the SEC cases of the feature.
2. Check for missing behavior, limits, messages, and permissions. Use the scope-gap procedure for product requirements the sources do not settle.
3. When code exists, read the files the feature touches. Find the models, services, routes, screens, and tests that exist now.
4. Write down the project facts that the tasks use: the folders, the test command, and the names of base classes.

## Scope gaps

1. Resolve implementation details in design or in the task. Ask the owner only about unresolved product behavior or a hard-to-change choice.
2. In a Draft feature spec, add an open item for the decision. Keep an Approved spec intact. Record the question and proposed amendment in the affected Draft task or task map.
3. Keep affected tasks Draft. Continue independent tasks that can follow the approved spec.
4. After the owner decides, update the feature spec and affected tests. Complete the feature-spec approval steps before you make the affected tasks Ready.

## Split the feature

1. Plan the smallest working path through the product. When it spans features, use the feature map in `PROJECT.md` for their order. Record the first working result and its prerequisites in the task maps.
2. Make each next task add one result to that path. For example: a second field type, an error case, or a screen.
3. Each task gives one result that a test can show. Examples: a route answers, a row is saved, a screen shows a value.
4. A task with no test of its own is not a task. Merge it into the task that uses it.
5. Use the result, independent tests, and known files to judge size. Estimate time only when comparable work gives a basis. Otherwise write "Unknown." in the estimate.
6. Split a task that has more than one independent result. Split by result, such as "the success path" and "the error path". Do not split by layer.
7. Give each task 1 to 4 acceptance tests.
    When a small part of a task can be `t0` or `t1`, such as stubs or test data, make the part its own task. Keep each part that needs a stronger tier in one task.
8. At about 15 tasks, review the feature boundary privately. Split only when separate workflows or deliverables can have their own specs and tests.
9. Each requirement goes in one or more tasks. Each task covers one or more requirements.
10. Put each task after the tasks that it uses. A dependency can name a task in another feature map. Use the full task ID.
11. Plan the screens and required screen behavior from the feature and UX documents. Name the task or tasks that deliver each screen. A screen can need more than one task.
12. For a shared screen, name the feature and tasks that create it. Add dependencies for each feature or task that needs it. Do not assume another task will build it.
13. Start a feature only after its prerequisite features are Done and their work is available on the feature branch. A later milestone also waits for the earlier milestone tests.

## Write the map

1. Write one row for each task: ID, title, result, covers, depends on, estimate, tier, and status.
    Choose the tier with [tiers.md](tiers.md). Write the plan on a `t3` model.
    When a row covers a `[security]` requirement, put the `S` IDs of its SEC cases in **Covers** too.
2. Write the result as a test result: "`GET /tasks/7/history` returns the 2 changes." Not: "History endpoint."
3. Under **Not in this feature**, list the work that a reader can expect, but that the feature does not include.
4. Estimate the agent runs: the tasks of each tier times the run limit in the `team-workflow` skill's `references/coordinator.md`. Write it in the summary for the approval.
    When the tasks of milestone 1 pass the **Milestone 1 size:** in `PROJECT.md`, stop. Ask the owner before you plan more.
5. Ask a person to approve the map. Record the name and the date on the `**Approved by:**` line.
6. After approval, write the task files. Use [write.md](write.md).

## Check before scheduling

Before assigning a task or batch, compare the current task map, task headers, and completion records. Use the task checker for the mechanical pass. Check:

1. Requirement coverage, intentional overlap, and whether any completed task already supplies the planned result.
2. Real dependencies, current dependency status, valid order, and absence of cycles.
3. Done records with the commit or change and acceptance evidence. Record **PASS** or **NOT RUN** for each acceptance test; deferred tests do not create duplicate work.
4. Agreement between the map and task-file headers, and a clear remaining result for the planned task.

Schedule only work that is not already covered. When records conflict or do not explain completion, reconcile the affected task, map, completion record, source or test files, and direct dependents only. Do not reread the whole repository or launch an unchanged duplicate run.

## Keep the map in step

The map row and the task file header both give **Status**, **Covers**, and **Tier**.

1. Before a task file exists, the approved map row is the source of truth. Copy its **Covers** and **Tier** into the new task file.
2. After the task file exists, its header is the source of truth for the three fields. Change them only in the task file. Then copy them into the map with the checker:

    ```sh
    python3 -I .agents/skills/docs-tasks/scripts/check_tasks.py docs --root . --sync-map
    ```

3. The script changes only those cells of the map. It keeps the other columns, the format, and the task order. It never changes a task file, so a Done task stays frozen.
4. In an Approved map, a new `R` or `Q` ID in **Covers** is a change of scope. So is a removed ID. The script reports it and does not change the map. Get the owner's approval. Then change the map, and add a row to its **Changes** table.
    An added `S` ID is not a change of scope when its SEC case covers an `R` ID of the same row. The script copies it into the map.
5. The script reports each value that is not correct, and each task with two rows or two files. Fix the source, and run the script again. A second run makes no change.

### Record progress as work finishes

1. When a task is completed, update its status and Done record immediately. Sync the task map before assigning the next task.
2. When the completed work also covers another open task, record the completed part in that task's work log. Name the source task and commit.
3. When only part of the other task is complete, revise its remaining work before assigning it. Keep the approved requirements and acceptance coverage.
4. When the other task's full result is complete, mark it Done. Add its Done record with the source commit and hand-back. Do not count the same changed lines twice. Sync the map. Record tests that did not run as NOT RUN.
5. When no task file exists, record the source task and commit in the map's **Changes** table. Update the row's status or remaining result there.
6. Do not schedule completed work. Do not run tests to decide whether to update task progress. Run tests on request and at the milestone end.
7. Follow the scope-gap procedure when a change alters approved requirements or acceptance coverage. A progress update alone does not change the feature scope.

## Write the task files in steps

A task file must give exact names and paths. Those names come from the code of the tasks before it.

1. Write the files for the first tasks, 3 or fewer.
2. When a task is Done, read its code. Then write the next task file.
3. When the code differs from the map, update the map and the later task files. Record the reason in **Changes**. Change **Status**, **Covers**, and **Tier** in the task file, and run `--sync-map`.
4. Do not write all the task files at the start. Files written too early hold guesses, and a developer cannot code from guesses.
5. Write the acceptance test code with each task file, and commit them together. See "Acceptance tests" in [write.md](write.md).

## Tasks that can run at the same time

The script finds the Ready and In progress tasks that can run at the same time. Two tasks can when neither depends on the other, and their **Changes** and **Keep working** sections share no file. It uses no model calls.

```sh
python3 -I .agents/skills/docs-tasks/scripts/parallel_tasks.py docs/milestones/milestone-1
```

Use one feature folder to limit the candidates to that feature. The script still reads dependencies from other feature folders. Do not write a "parallel" mark in the map. The script reads the facts from **Depends on**, **Changes**, and **Keep working**. Parallel runs use more tokens at the same time, so the owner chooses to run them at the same time or one at a time.

## Size of the change

The hand-back checker prints the changed lines of code and of tests for each Done task. The coordinator copies them into the task's **Done record:** line. A change of more than 400 lines of code, tests not counted, gets a size flag. A reviewer reads a large change less well. Two size flags on one feature mean that the plan made the tasks too large. Then record a Specification lesson with the `team-workflow` skill's `references/lessons.md`.
