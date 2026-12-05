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

Setup writes the agent files to `.claude/agents/` for Claude Code and `.codex/agents/` for Codex.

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

## Order of work for a feature

1. The coordinator gets an Approved REQ. The `docs-features` skill has the rules.
2. `qa` and `security` write their cases and acceptance tests, before the code.
3. The coordinator plans the tasks with the `docs-tasks` skill.
4. For each Ready task: `developer` codes, `reviewer` reviews, then `qa` and `security` test.
5. The coordinator uses the `definition-of-done` skill, and reports to the owner.

## Read more only when needed

| Task | Read | Template |
| --- | --- | --- |
| Write a handoff, or a hand-back | This file | [assets/handoff-template.md](assets/handoff-template.md) |
| Branches, worktrees, commits, and merges for agent work | [references/git.md](references/git.md) | |
| Read CI results, and choose the checks for CI | [references/ci.md](references/ci.md) | |
