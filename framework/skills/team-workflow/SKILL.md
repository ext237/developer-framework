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

Main session: read [references/coordinator.md](references/coordinator.md) before you plan, assign, or hand off work. It has the order of work, the model tiers, and the token use report.

## Roles

The main session is the coordinator. It talks to the owner, gives work to the role agents, and checks what they hand back.

| Agent | Does | Edits | Agent file |
| --- | --- | --- | --- |
| Coordinator (main session) | Plans, assigns, checks hand-backs, reports to the owner | Documents | The project's `AGENTS.md` |
| `developer` | Codes one Ready task | Source and developer tests | `developer` |
| `reviewer` | Reviews a change that it did not write | Nothing | `reviewer` |
| `apple-ui-designer` | Designs native Apple screens when installed | Draft UX documents | `apple-ui-designer` |
| `qa` | Writes and runs QA cases and acceptance tests | Tests and QA documents | `qa` |
| `security` | Writes and runs SEC cases, reviews security | Security tests and SEC documents | `security` |
| `security-validator` | Tries to disprove each security finding | Its run folder only | `security-validator` |
| `performance` | Measures a change, and tests faster versions in a separate folder. Optional. | Its run folder only | `performance` |

## Test folders

Use the folders that the project's test tools require. When the project has no folders yet, use these:

| Tests | Folder | Owner |
| --- | --- | --- |
| Unit and integration tests | `tests/unit/`, `tests/integration/` | `developer` |
| Browser and acceptance tests | `tests/e2e/` | `qa` |
| Accessibility tests | `tests/accessibility/` | `qa` |
| Security tests and scanner plans | `tests/security/` | `security` |

## Always apply

Write each handoff, hand-back, findings file, notice, and lesson with the `asd-ste100` skill. Load it before you write. Handoffs and hand-backs use its `agent` profile.

1. Give each agent one handoff with all the facts it needs. An agent starts with no memory of this session.
2. A separate `reviewer` agent does the code review at merge, also when nobody in this session wrote the code. Never review in the author's session.
3. Give each agent that edits files its own branch or worktree. Two agents never edit one working folder at a time.
4. Check each hand-back against the files and the test results. Do not accept a summary as proof.
5. Show each failed, blocked, or not-run check to the owner. Never hide one in a summary.
6. Only the people in `AGENTS.md` merge into `main` and release. A role agent never merges.
    In a development round, the coordinator merges task and feature branches into the milestone branch. See "Milestone branches" in [references/git.md](references/git.md).
7. For small work, the main session can code. A separate `reviewer` agent still reviews it at merge.
8. After a `reviewer` hand-back, run `git status --porcelain` in the reviewer's working folder. The output must be empty.
    A change by the reviewer fails the review. Discard the change, and give the review to a new `reviewer` agent.
9. After a `performance` or `security-validator` hand-back, run `git status --porcelain` in its working folder. The output can show only files in `.agents/runs/`.
    Discard each other change, and report it to the owner.

After a permission denial, a role agent reports the action and the exact rule that it needs to the coordinator.
The coordinator changes the rule when the owner asked for the action, and the role agent retries. The coordinator does not send the work back to the owner. See "Permission blocks" in [references/coordinator.md](references/coordinator.md).
Continue the work that the permission does not block.

## Merge review stage

**Goal:** at merge, each reviewer looks at one area. The developer gets one list of findings and fixes the change one time.

**When:** at merge. No reviewer, QA, or security agent runs after each task. The coordinator checks each hand-back and its test results. When the owner asks to merge, the coordinator asks which reviews to run: the code review, the QA run, and the security review. Asking to merge does not start a review. The coordinator runs only the reviews that the owner requests.

A milestone merge into `main` is different. It needs the code review, the QA run, and the security review of each feature. The coordinator reminds the owner, and runs them when the owner approves. Complete milestone tests before work on the next milestone. In a development round, code reviews happen only at the end of a milestone. A task or feature merge into the milestone branch starts no review. A review starts when the owner requests it. It also starts when the owner says to finish the coding and then do the reviews. See "Merge a milestone into main" in [references/git.md](references/git.md).

`performance` is not part of this change. It runs when the developer wrote "Measure" for the performance impact, or when the owner asks. Do not start it for other changes.

1. Start the reviewers at the same time, on the same final commit. Give each one its own working folder.
    - `reviewer`: the code review, at merge. It runs on the `t0` model by default. Give it the repository and the branch only. See "Code reviews" in [references/coordinator.md](references/coordinator.md).
    - `security`: when the change touches a `[security]` requirement, permissions, input, personal data, files, secrets, or external services. When it reports findings, start `security-validator` on them before step 6.
2. Each reviewer reports only the findings in its own area. See the table below.
    For a problem in a different area, the reviewer writes one line under "For other reviewers". It does not write a finding.
3. Before acting on a finding from an outside LLM, automated review tool, previous review, or a reviewer whose claim conflicts with an approved design, use "Triage external or conflicting findings" in `references/coordinator.md`. This focused check classifies the finding and records its evidence; it does not create a second full review. A normal reviewer validates its own findings, and security findings continue through the security-validator process.
    Copy each finding into one findings file: `.agents/runs/<task ID>/findings.md`. Use [assets/findings-template.md](assets/findings-template.md). This file is the raw output of the review.
    Write each Blocking and Major finding as a defect record, with the `defects` skill. A security defect goes to the place on the **Security defects:** line of `AGENTS.md`, not to the DEFECTS file. Write a one-line pointer in the DEFECTS file: the defect ID and where the details are. Write its defect ID in the findings file.
4. When two findings have the same file, the same line, and the same cause, keep one. Keep the higher severity, and record both reviewers.
5. Give each "For other reviewers" line to the owner of that area. When that reviewer has handed back, start it again for the line only.
6. The coordinator applies each mechanical fix. See "Mechanical fixes" in [references/coordinator.md](references/coordinator.md). Give the other defect IDs to the developer in one handoff. The developer reads each defect record, fixes each one in one change, and adds an attempt to each record.
7. Each reviewer verifies only its own findings, on the fix commit. The coordinator writes the result on the **Check:** line of the attempt: Accepted, or Rejected with the reason. A rejected attempt goes back to the developer. The `defects` skill limits the attempts. The `reviewer` also reviews the full fix diff.
8. An Advisory finding does not stop the merge. At the end of the task, show each Advisory finding to the owner. The owner makes a task for it, or closes it.
9. At the end of the task, record the lessons from the Blocking and Major findings. Use [references/lessons.md](references/lessons.md).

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
| Plan the order of work, assign a tier, or report the token use | [references/coordinator.md](references/coordinator.md) | |
| Combine the findings of the merge review stage | "Merge review stage" in this file | [assets/findings-template.md](assets/findings-template.md) |
| Plan QA for work that automated tests cannot test, such as a Lightroom Classic plug-in | The `docs-features` skill's `references/qa.md`, "Manual-verification mode" | |
| Write a rule for one project that differs from a skill, such as "no animation" | "Project charter" in [references/coordinator.md](references/coordinator.md) | [assets/charter-template.md](assets/charter-template.md) |
| Record a lesson for the framework, or send one | [references/lessons.md](references/lessons.md) | [assets/lessons-template.md](assets/lessons-template.md) |
| Branches, worktrees, commits, and merges for agent work | [references/git.md](references/git.md) | |
| Read CI results, and choose the checks for CI | [references/ci.md](references/ci.md) | |
