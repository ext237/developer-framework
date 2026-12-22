# Ready check

**Goal:** prove that a person or an agent can code from the task, before the task goes to them.

The ready check is the measure of a task. A task has no word limit. A task passes when a reader on its own tier can build well-made code from it. The code meets the spec, is fast, is secure, and is well organized.

A task can pass each writing rule and still give nothing to code. The ready check finds that.

## Steps

1. Run the document check on the task file and its map. Fix each failure.

    ```sh
    python3 -I .agents/skills/docs-repository/scripts/check_docs.py --root . <task file> <task map>
    ```

2. Give the task to a reader who did not write it. Use an independent agent with no memory of the plan. Give one reader the full batch of task files. See Reader reuse below.
    Use a reader of the task's tier. For `t0`, use a `t1` reader. When a reader of that tier cannot code from the task, the coder of that tier cannot either.
    Skip the reader for a small `t0`, `t1`, or `t2` task: the checkers pass, and the task changes 3 files or fewer. Write `**Ready check:** Skipped, small task, <date>.` Then go to step 8.
3. The reader gets the task file, its test file, and the repository only. The reader does not code.
4. The reader writes only the questions that block a correct contract: see the two classes of decision in [write.md](write.md). A local choice is not a question.
5. The reader also writes the first 3 things they will do, with file paths.
    The reader also lists each rule that only an example shows, with no sentence that states it.
6. When the reader has a question, the author adds the fact to the task. Each task gets one reader round and one revision. After the revision, the task is Ready. Do not start a second reader round.
    A local question that stays open goes to the developer. When the reader needs many facts to build one result, split the task.
7. When the reader has no questions, and their first 3 steps agree with **Changes**, the task passes.
    When the reader of a `t0` or `t1` task has questions that the author cannot answer with facts, raise the tier.
    When a round gives only Advisory or local findings, the task passes. Do not revise it.
8. Write the reader and the date on the `**Ready check:**` line. Set the status of the task file to `Ready`. Then run the task checker with `--sync-map`.
    Before you set a Swift task to `Ready`, confirm that each new or changed acceptance test passed `swiftlint lint --no-cache --strict <test-file>`. The task author runs it from the directory with the project's SwiftLint config.
9. Commit the Ready task and its acceptance tests. Before developer handoff, check the exact base commit for the worktree.

    ```sh
    python3 -I .agents/skills/docs-tasks/scripts/check_tasks.py docs --root . --handoff-base <commit> --task JAMES-004-T02
    ```

    Each `**Test file:**` must exist in that commit. Fix any failure before handoff.

## Design check

**Goal:** find a design choice that the task author made up, before weak models copy it into the code.

The ready check proves that a reader can code from a task. It does not prove that the design is correct. Do the design check for each new batch of task files. Do it after the Ready checks and before you hand off the batch.

1. List the new contract choices, and the choices without a source tag. A choice tagged `local` is not listed. The script uses no model calls.

    ```sh
    python3 -I .agents/skills/docs-tasks/scripts/check_tasks.py docs --root . --new-choices --task JAMES-004-T02
    ```

    When the list is empty, the design check is done. Do not start an agent.
2. Repeat `--task` for each task in the batch. Give the list to a separate `reviewer` agent. Give it the batch and earlier tasks that define contracts the batch uses.
3. The reviewer gives one line for each problem: the choice, the problem, and a source in the project.
4. A choice that is hard to change goes to the owner. Examples: a database schema, a public API, and a new dependency. The author fixes each other problem, or writes the reason in the task.
5. After the reader, record the design reviewer and date on each **Ready check:** line: `Review agent, 2026-12-03. Design check: reviewer, 2026-12-03.`

## Reader prompt

> Read `<task path>`. Do not write code. Read the repository files that the task names.
> List only the questions that block a correct contract: a public API, a stored data format, a behavior that the user sees, or a security control.
> A local choice is not a question: a private name, a helper, an internal type, or handling of bad input. Standard practice decides it.
> List each rule that only an example shows.
> Then list the first 3 things you will do, with the file paths.
> When you have no questions, write "No questions."

## Review checks

Use these checks when you review a task, and when you review a task map.

1. The goal gives a result that a test can show.
2. The task copies the text of each requirement that it covers.
3. Each path in **Current state** exists or names the task that adds it. The first scaffold task can have no current paths.
4. **Changes** names each function, route, table, or screen, with its types.
5. **Data and examples** gives one exact input and its exact output.
6. **Errors** names each failure and its result.
7. Each acceptance test has exact values, a test name, and a test file.
8. **Not in this task** names the task that does that work.
9. **Questions** is "None." for a Ready task, or has only answered questions from the build.
10. No word in the table in [write.md](write.md) hides a missing fact.
11. The task does not repeat rules from `AGENTS.md`.
12. The map covers each requirement. Each dependency names an earlier task in this or another feature map.
13. The **Tier:** agrees with the rules in [tiers.md](tiers.md), and with the map.
14. Each **Controls** line is an exact control with values, or "None." with a reason. The `security` agent checks that the controls are correct and complete for a task with an `S` ID.
15. The test file has a test for each acceptance test, and each test compares a result with an exact value. No test uses special values only to pass, such as a test that checks one input by name.
16. A task that covers a `[security]` requirement or has an `S` ID has a `property` test, on each tier. A `t3` or `t4` task has an **Invariants:** line. Each rule on that line about money, counts, permissions, or dates has a `property` test. A filled **Controls** line alone does not need one. See "Acceptance tests" in [write.md](write.md).
17. Each item in **Keep working** exists.

## Reader reuse

Use one independent reader for a batch of tasks of the same tier. Give each task its own assessment. The reader must not use facts from another task to fill a gap. Keep the existing inputs and pass criteria for each task.

Do not start a second round. The author's one revision ends the check. When the revision changes the design, a requirement, a dependency, or test behavior, tell the coordinator. The coordinator uses the run budget in the `team-workflow` skill's `references/coordinator.md`.
