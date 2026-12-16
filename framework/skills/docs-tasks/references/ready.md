# Ready check

**Goal:** prove that a person or an agent can code from the task, before the task goes to them.

A task can pass each writing rule and still give nothing to code. The ready check finds that.

## Steps

1. Run the checker. Fix each failure.

    ```sh
    python3 -I .agents/skills/docs-tasks/scripts/check_tasks.py docs --root .
    ```

2. Give the task to a reader who did not write it. Use a separate agent with no memory of the plan.
    Use a reader of the task's tier. When a reader of that tier cannot code from the task, the coder of that tier cannot either.
3. The reader gets the task file and the repository only. The reader does not code.
4. The reader writes each question that they must ask before they can code.
5. The reader also writes the first 3 things they will do, with file paths.
6. When the reader has a question, the author adds the fact to the task. Then run the check again.
7. When the reader has no questions, and their first 3 steps agree with **Changes**, the task passes.
    When the reader of a `t0` or `t1` task has questions that the author cannot answer with facts, raise the tier.
8. Write the reader and the date on the `**Ready check:**` line. Set the status to `Ready`.

## Reader prompt

> Read `<task path>`. Do not write code. Read the repository files that the task names.
> List each question that you must ask before you can code this task.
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
