# Coordinator

The main session reads this file before it plans, assigns, or hands off work. Role agents do not need it.

## Order of work for a feature

1. The coordinator gets an Approved feature spec. Before approval, the feature spec passed the clarity check. The `docs-features` skill has the rules.
2. When a trigger in the `docs-features` skill's `references/design.md` applies, write the DESIGN document on `t3`. The owner approves it when it has a choice that is hard to change.
3. `qa` and `security` write their cases and acceptance tests, before the code.
4. The coordinator plans the tasks with the `docs-tasks` skill. The task author writes the acceptance test code with each task file, and commits them together. Each task passes the Ready check. Each new batch passes the design check before handoff. See the `docs-tasks` skill's `references/ready.md`.
5. For each Ready task: `developer` codes. Then the review stage starts. See "Review stage" in `SKILL.md`.
    Before handoff, run the task checker with `--handoff-base <commit> --task <ID>` against the developer's exact base commit.
    Stop the handoff if a protected acceptance test is missing from that commit.
    Before you start two tasks at the same time, run `parallel_tasks.py docs/features` from the `docs-tasks` skill. Show the pairs to the owner. The owner chooses to run them at the same time or one at a time.
6. After the review stage, `security` adds the cases for the code, then `qa` and `security` test. A failed case is a defect. Write it with the `defects` skill, in the feature's DEFECTS file. Write a security defect in the place on the **Security defects:** line of `AGENTS.md`. Then write a one-line pointer in the DEFECTS file: the defect ID and where the details are. It goes back to the developer in the same way as a review finding.
7. At Done, add the **Done record:** line to the task: the date, the commit, the changed lines of code and of tests from the hand-back checker, and the hand-back. After that, nobody changes the task file. A later change is a new task.
    When a feature has two size flags (more than 400 changed lines of code in a task), record a Specification lesson: the plan made the tasks too large. See [lessons.md](lessons.md).
8. The coordinator uses the `definition-of-done` skill, and reports to the owner. The report includes each Advisory finding, and each lesson that the coordinator recorded or sent. See [lessons.md](lessons.md).

## Permission blocks

When the owner gives a specific change to `models.json` or the local allow list, apply the requested edit.
Use the normal edit tool. If the tool asks for approval, show the prompt to the owner.

1. Show the owner the blocked action and the exact allow rule in one line.
2. Ask the owner once for approval.
3. Keep the coding task with the developer. Resume the developer after the permission changes.
4. Continue work that does not need the permission.

## Model tiers

**Goal:** low-risk work goes to a lower-cost model. High-risk work always goes to the strongest model.

A tier is a level of model strength: `t0` (weakest) to `t4` (strongest). `t4` is only for the code that enforces security, and high-risk code. `.agents/agents/models.json` names the model of each tier. No other file names a model.

1. Give each task to the agent for the **Tier:** of its task file.
    When the `runner` of the tier in `models.json` is the other runtime, run that runtime instead. See "Choose the runtime of a task" in the `docs-tasks` skill's `references/tiers.md`.

    | Tier | Developer | Reviewer |
    | --- | --- | --- |
    | `t0` | The `t0` command in `models.json`. When the command is empty, the `t1` runner | `reviewer` |
    | `t1` | `developer-t1` | `reviewer` |
    | `t2` | `developer` | `reviewer` |
    | `t3` | `developer-t3` | `reviewer-t3`. Also `security` for a `[security]` task. |
    | `t4` | `developer-t4` | `reviewer-t3`, and `security-t4` |

2. When a task file has no **Tier:**, use `t2`.
3. Write each feature spec, each task map, and each task file on a `t3` model. Write each task to the lowest tier that it can fit. When the main session uses a lower model, tell the owner before you start.
4. Use a `t2` model for the main session for other work.
5. A developer never guesses on a gap in the task. It hands back **Question** or **Escalated**. Run `check_handback.py` on each of these hand-backs and on each **Done** hand-back. Give `--base` and the base commit of the handoff. The checker fails a change to a protected test file, a new skip marker, and a missing **Acceptance:** line.
    Answer each question in the task file. Give an escalated task to the next tier up. Do the same when its change fails the acceptance tests.
    The `docs-tasks` skill's `references/tiers.md` has the steps, in "Questions and escalation claims".
6. Group the small `t0` and `t1` tasks of one feature into one handoff when they change different files. Each agent start reads its skills again.
7. Write the task ID on the **Task:** line of each handoff. The usage log finds the task ID in the handoff.

## Token use

**Goal:** the owner sees which agent used the tokens, on which task, and at which tier.

In Claude Code, the hooks write one line to `.claude/hooks/state/usage.jsonl` at each stop of the main session and of each agent.
The line gives the agent, its tier, the task ID, the tokens of each model, the start, and the duration. The line has no message text.

1. After each hand-back, add the runs to the activity file. The command prints one line.

    ```sh
    python3 -I .agents/skills/team-workflow/scripts/usage_report.py --export agent-logs/activity.csv > /dev/null
    ```

    `agent-logs/activity.csv` is the one record of the agent runs of the project. It has one row for each model of each run. Each row gives the start, the duration, the task, the agent, the tier, the model, the tokens, and the hand-back result. `start` is the date and time when the run started, in UTC, in ISO 8601 format: `2026-12-16T21:12:00Z`. `duration_ms` is the time from the start to the last line of the run, in milliseconds. It includes the time that the run waits for a person. Git tracks it. Commit it with the feature.
    Never open the activity file. Run the report, and read its short output.
    Save each hand-back as `.agents/runs/<task ID>/hand-back-<role>.md` before the export, such as `hand-back-developer.md`. The report reads the result from it.
2. At the end of each feature, run `--by task`. Show the totals and each flag to the owner.

3. Use `--by agent`, `--by tier`, or `--by model` for other totals. Use `--since 2026-12-01` for one period.
4. For each flag, tell the owner the cause and one change. Example: "T03 ran on `t3`, but its tier is `t1`. The `t1` agent stopped two times, because the task had no types."
5. Do not edit or delete the usage log or `agent-logs/activity.csv` by hand. Only the report adds rows. Only the owner deletes rows.
6. The report also reads the Codex session files in `~/.codex/sessions/` for this project. Use `--by runtime` to compare Claude Code and Codex.
7. The report also reads the Claude Code session files of each worktree. Example: a `t0` run in a worktree without the hooks. These runs show as agent `worktree`, with the tier of their task.

## Model probation

**Goal:** a new model proves itself on real work, with no separate evaluation runs.

A model is on probation at its tier until it has 3 clean tasks in a row. A clean task has a **Done** result, no Blocking or Major finding, and no rejected question or claim. A failed task starts the count again, also after the model was trusted. The report calculates the status from the activity file:

```sh
python3 -I .agents/skills/team-workflow/scripts/usage_report.py --probation
```

The report finds the real model of each run in the session files. Thus it also finds a change in the model of the main session, which a tier with an empty model name uses.

1. Before you assign a task, and after each export, run `--probation`. Write a notice for each change in its output.
2. While a tier is on probation:
    - give it only small tasks: 1 or 2 files, with clear acceptance tests;
    - the `reviewer` and the `security` agent review each task of the tier, at each risk level;
    - check the diff against the task yourself, and check each question and claim of the tier.
3. When a probation task fails, the owner keeps the model, or changes it back.
4. Probation shows basic fitness only. After it, continue to record each rejected question and claim in the **Work log**.

## Notices for the owner

**Goal:** the owner sees each event that needs the owner, also when the chat has many messages.

`agent-logs/notices.md` is the inbox of the owner. Git tracks it. Make it from [../assets/notices-template.md](../assets/notices-template.md) when you write the first notice.

1. Write one line for each event, with the date. Events: a change in the `--probation` output, a question that you cannot answer, and a design choice for the owner.
2. Each line points to its source, such as a task file or a findings file. Do not copy the source into the notice.
3. Before you plan or assign work in a session, show each open notice to the owner. Load the skills for the request first.
4. `AGENTS.md` can say that notices also go to GitHub. Then also make a GitHub issue for each notice, with the label `agent-notice`.
5. Only the owner marks a notice as read.
