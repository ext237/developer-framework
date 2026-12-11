---
name: team-workflow
description: How the main session and the role agents (developer, reviewer, QA, security) share work - who does what, the handoff and hand-back format, branches and worktrees, and CI. Use when assigning work to an agent, handing work back, or setting up Git or CI for agent work.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Team workflow

**Goal:** each piece of work goes to the right agent with all the facts it needs. No agent approves its own work.

## Roles

The main session is the coordinator. It talks to the owner, gives work to the role agents, and checks what they hand back.

| Agent | Does | Edits | Agent file |
| --- | --- | --- | --- |
| Coordinator (main session) | Plans, assigns, checks hand-backs, reports to the owner | Documents | The project's `AGENTS.md` |
| `developer` | Codes one Ready task | Source and developer tests | `developer` |
| `reviewer` | Reviews a change that it did not write | Nothing | `reviewer` |
| `qa` | Writes and runs QA cases and acceptance tests | Tests and QA documents | `qa` |
| `security` | Writes and runs SEC cases, reviews security | Security tests and SEC documents | `security` |
| `performance` | Measures a change, and tests faster versions in a separate folder. Optional. | Its run folder only | `performance` |

Setup writes the agent files to `.claude/agents/` for Claude Code and `.codex/agents/` for Codex.
Some roles also have tier copies with a different model, such as `developer-t1`, `reviewer-t3`, and `security-t4`. See "Model tiers".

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
3. Write each REQ and each task map on a `t3` model. When the main session uses a lower model, tell the owner before you start.
4. Use a `t2` model for the main session for other work. Each read and each handoff in the main session costs at the main session's tier.
5. When an agent stops because the work is above its tier, give the task to the next tier up.
    Do the same when its change fails the acceptance tests. The `docs-tasks` skill's `references/tiers.md` has the steps.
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

    `docs/token-usage.csv` is the one record of the token use of the project. It has one row for each model of each run, with the feature and the task. Commit it with the feature. A spreadsheet opens it.

2. Use `--by agent`, `--by tier`, or `--by model` for other totals. Use `--since 2026-12-01` for one period.
3. For each flag, tell the owner the cause and one change. Example: "T03 ran on `t3`, but its tier is `t1`. The `t1` agent stopped two times, because the task had no types."
4. Do not edit or delete the usage log or `docs/token-usage.csv` by hand. Only the report adds rows. Only the owner deletes rows.
5. The report also reads the Codex session files in `~/.codex/sessions/` for this project. Use `--by runtime` to compare Claude Code and Codex.
6. The report also reads the Claude Code session files of each worktree. Example: a `t0` run in a worktree without the hooks. These runs show as agent `worktree`, with the tier of their task.

## Test folders

Use the folders that the project's test tools require. When the project has no folders yet, use these:

| Tests | Folder | Owner |
| --- | --- | --- |
| Unit and integration tests | `tests/unit/`, `tests/integration/` | `developer` |
| Browser and acceptance tests | `tests/e2e/` | `qa` |
| Accessibility tests | `tests/accessibility/` | `qa` |
| Security tests and scanner plans | `tests/security/` | `security` |

## Always apply

1. Give each agent one handoff with all the facts it needs. An agent starts with no memory of this session.
2. A separate `reviewer` agent does each review, also when nobody in this session wrote the code. Never review in the author's session.
3. Give each agent that edits files its own branch or worktree. Two agents never edit one working folder at a time.
4. Check each hand-back against the files and the test results. Do not accept a summary as proof.
5. Show each failed, blocked, or not-run check to the owner. Never hide one in a summary.
6. Only the people in `AGENTS.md` merge and release. An agent never merges its own change.
7. For small work, the main session can code. A separate `reviewer` agent still reviews it.
8. After a `reviewer` hand-back, run `git status --porcelain` in the reviewer's working folder. The output must be empty.
    A change by the reviewer fails the review. Discard the change, and give the review to a new `reviewer` agent.
9. After a `performance` hand-back, run `git status --porcelain` in its working folder. The output can show only files in `.agents/runs/`.
    Discard each other change, and report it to the owner.

## Order of work for a feature

1. The coordinator gets an Approved REQ. The `docs-features` skill has the rules.
2. `qa` and `security` write their cases and acceptance tests, before the code.
3. The coordinator plans the tasks with the `docs-tasks` skill.
4. For each Ready task: `developer` codes. Then the review stage starts. See "Review stage".
5. After the review stage, `security` adds the cases for the code, then `qa` and `security` test.
6. The coordinator uses the `definition-of-done` skill, and reports to the owner. The report includes each Advisory finding.

## Review stage

**Goal:** each reviewer looks at one area. The developer gets one list of findings and fixes the change one time.

1. Start the reviewers at the same time, on the same final commit. Give each one its own working folder.
    - `reviewer`: for each change.
    - `security`: when the change touches a `[security]` requirement, permissions, input, personal data, files, secrets, or external services.
    - `performance`: when the developer wrote "Measure" for the performance impact, or when the owner asks. Do not start it for other changes.
2. Each reviewer reports only the findings in its own area. See the table below.
    For a problem in a different area, the reviewer writes one line under "For other reviewers". It does not write a finding.
3. Copy each finding into one findings file: `.agents/runs/<task ID>/findings.md`. Use [assets/findings-template.md](assets/findings-template.md).
4. When two findings have the same file, the same line, and the same cause, keep one. Keep the higher severity, and record both reviewers.
5. Give each "For other reviewers" line to the owner of that area. When that reviewer has handed back, start it again for the line only.
6. Give the full list to the developer in one handoff. The developer fixes each Blocking and Major finding in one change.
7. Each reviewer verifies only its own findings, on the fix commit. The `reviewer` also reviews the full fix diff.
8. An Advisory finding does not stop the merge. At the end of the task, show each Advisory finding to the owner. The owner makes a task for it, or closes it.

| Area | Owner | Includes |
| --- | --- | --- |
| Correctness | `reviewer` | Logic, errors, design, structure, requirements, tests, documents, and the results of the linters and `check_diff.py` |
| Clear performance problems | `reviewer` | The checks in the `performance` skill's `references/review.md`, such as a query in a loop or a list without a limit |
| Security | `security` | Each check in the `security-review` skill |
| Measured performance | `performance` | Benchmarks, a slower result than the base commit, and faster versions that a benchmark proves |

## Read more only when needed

| Task | Read | Template |
| --- | --- | --- |
| Write a handoff, or a hand-back | This file | [assets/handoff-template.md](assets/handoff-template.md) |
| Choose a tier, run a `t0` task, or raise the tier of a task | The `docs-tasks` skill's `references/tiers.md` | |
| Report the token use of the agent runs | "Token use" in this file | |
| Combine the findings of the review stage | "Review stage" in this file | [assets/findings-template.md](assets/findings-template.md) |
| Branches, worktrees, commits, and merges for agent work | [references/git.md](references/git.md) | |
| Read CI results, and choose the checks for CI | [references/ci.md](references/ci.md) | |
