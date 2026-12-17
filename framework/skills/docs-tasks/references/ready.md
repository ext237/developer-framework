# Ready check

**Goal:** prove that a person or an agent can code from the task, before the task goes to them.

The ready check is the measure of a task. A task has no word limit. A task passes when a reader on its own tier can build well-made code from it: code that meets the spec, is fast, is secure, and is well organized.

A task can pass each writing rule and still give nothing to code. The ready check finds that.

## Steps

1. Run the checker. Fix each failure.

    ```sh
    python3 -I .agents/skills/docs-tasks/scripts/check_tasks.py docs --root .
    ```

2. Give the task to a reader who did not write it. Use a separate agent with no memory of the plan.
    Use a reader of the task's tier. When a reader of that tier cannot code from the task, the coder of that tier cannot either.
3. The reader gets the task file, its test file, and the repository only. The reader does not code.
4. The reader writes each question that they must ask before they can code. Each guess that the reader must make is a question.
5. The reader also writes the first 3 things they will do, with file paths.
    The reader also lists each rule that only an example shows, with no sentence that states it.
6. When the reader has a question, the author adds the fact to the task. Then run the check again.
    When the reader needs many facts to build one result, split the task.
7. When the reader has no questions, and their first 3 steps agree with **Changes**, the task passes.
    When the reader of a `t0` or `t1` task has questions that the author cannot answer with facts, raise the tier.
8. Write the reader and the date on the `**Ready check:**` line. Set the status to `Ready`.

## Design check

**Goal:** find a design choice that the task author made up, before weak models copy it into the code.

The ready check proves that a reader can code from a task. It does not prove that the design is correct. Do the design check one time for each feature, after the ready check of each task, and before the first task goes to a developer.

1. List the new design choices, and the choices without a source tag. The script uses no model calls.

    ```sh
    python3 -I .agents/skills/docs-tasks/scripts/check_tasks.py docs --root . --new-choices
    ```

    When the list is empty, the design check is done. Do not start an agent.
2. Give the list to a separate `reviewer` agent, not the author. Give it the task files of the feature too. It reads the full tasks only to find conflicts between tasks. Example: T05 does not expect the data shape from T02.
3. The reviewer gives one line for each problem: the choice, the problem, and a source in the project.
4. A choice that is hard to change goes to the owner. Examples: a database schema, a public API, and a new dependency. The author fixes each other problem, or writes the reason in the task.
5. Write the reviewer and the date on the **Ready check:** line of each task, after the reader: `Review agent, 2026-12-03. Design check: reviewer, 2026-12-03.`

## Reader prompt

> Read `<task path>`. Do not write code. Read the repository files that the task names.
> List each question that you must ask before you can code this task. Each guess is a question.
> List each rule that only an example shows.
> Then list the first 3 things you will do, with the file paths.
> When you have no questions, write "No questions."

## Review checks

Use these checks when you review a task, and when you review a task map.

1. The goal gives a result that a test can show.
2. The task copies the text of each requirement that it covers.
3. Each path in **Current state** exists in the code.
4. **Changes** names each function, route, table, or screen, with its types.
5. **Data and examples** gives one exact input and its exact output.
6. **Errors** names each failure and its result.
7. Each acceptance test has exact values, a test name, and a test file.
8. **Not in this task** names the task that does that work.
9. **Questions** is "None." for a Ready task, or has only answered questions from the build.
10. No word in the table in [write.md](write.md) hides a missing fact.
11. The task does not repeat rules from `AGENTS.md`.
12. The map covers each requirement, and each task depends only on tasks before it.
13. The **Tier:** agrees with the rules in [tiers.md](tiers.md), and with the map.
14. Each **Controls** line is an exact control with values, or "None." with a reason. The `security` agent checks that the controls are correct and complete for a task with an `S` ID.
15. The test file has a test for each acceptance test, and each test compares a result with an exact value. No test uses special values only to pass, such as a test that checks one input by name.
16. A rule that must always be true has a `property` test. See "Acceptance tests" in [write.md](write.md).
17. Each item in **Keep working** exists.
18. The map gives each task a slice, and each slice of the feature spec has a task.
