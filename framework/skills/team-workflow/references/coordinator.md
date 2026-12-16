# Coordinator

The main session reads this file before it plans, assigns, or hands off work. Role agents do not need it.

## Order of work for a feature

1. The coordinator gets an Approved REQ. The `docs-features` skill has the rules.
2. `qa` and `security` write their cases and acceptance tests, before the code.
3. The coordinator plans the tasks with the `docs-tasks` skill. Each task passes the ready check, and the feature passes the design check. See the `docs-tasks` skill's `references/ready.md`.
4. For each Ready task: `developer` codes. Then the review stage starts. See "Review stage" in `SKILL.md`.
5. After the review stage, `security` adds the cases for the code, then `qa` and `security` test.
6. The coordinator uses the `definition-of-done` skill, and reports to the owner. The report includes each Advisory finding, and each lesson that the coordinator recorded or sent. See [lessons.md](lessons.md).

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
3. Write each REQ, each task map, and each task file on a `t3` model. Write each task to the lowest tier that it can fit. When the main session uses a lower model, tell the owner before you start.
4. Use a `t2` model for the main session for other work.
5. A developer never guesses on a gap in the task. It hands back **Question** or **Escalated**. Run `check_handback.py` on each of these hand-backs, and on each **Done** hand-back of a `t0` or `t1` task.
    Answer each question in the task file. Give an escalated task to the next tier up. Do the same when its change fails the acceptance tests.
    The `docs-tasks` skill's `references/tiers.md` has the steps, in "Questions and escalation claims".
6. Group the small `t0` and `t1` tasks of one feature into one handoff when they change different files. Each agent start reads its skills again.
7. Write the task ID on the **Task:** line of each handoff. The usage log finds the task ID in the handoff.

## Token use

**Goal:** the owner sees which agent used the tokens, on which task, and at which tier.

In Claude Code, the hooks write one line to `.claude/hooks/state/usage.jsonl` at each stop of the main session and of each agent.
The line gives the agent, its tier, the task ID, and the tokens of each model. The line has no message text.

1. At the end of each feature, run the report with `--export`. Show the totals and each flag to the owner.

    ```sh
    python3 -I .agents/skills/team-workflow/scripts/usage_report.py --by task --export docs/token-usage.csv
    ```

    `docs/token-usage.csv` is the one record of the token use of the project. It has one row for each model of each run, with the feature and the task. Commit it with the feature.

2. Use `--by agent`, `--by tier`, or `--by model` for other totals. Use `--since 2026-12-01` for one period.
3. For each flag, tell the owner the cause and one change. Example: "T03 ran on `t3`, but its tier is `t1`. The `t1` agent stopped two times, because the task had no types."
4. Do not edit or delete the usage log or `docs/token-usage.csv` by hand. Only the report adds rows. Only the owner deletes rows.
5. The report also reads the Codex session files in `~/.codex/sessions/` for this project. Use `--by runtime` to compare Claude Code and Codex.
6. The report also reads the Claude Code session files of each worktree. Example: a `t0` run in a worktree without the hooks. These runs show as agent `worktree`, with the tier of their task.
