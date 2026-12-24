# Handoff and hand-back

Copy the part that you need into the message to the agent. Replace each part in [square brackets].

## Handoff (coordinator to agent)

**Agent:** [developer, reviewer, qa, security, performance, or apple-ui-designer. For a tier copy: developer-t1, developer-t3, developer-t4, reviewer-t3, or security-t4]
**Tier:** [t0, t1, t2, t3, or t4, from the task file]
**Task:** [task ID, such as JAMES-004-T02, or the defect ID. The usage log reads the ID from the handoff.]
**Work:** [one sentence: the result that the agent must give]
**Read first:** [task file, feature spec, QA, SEC, or defect record path]
**Skills:** [each skill that the work needs and the agent's file does not have, or "None". Apple UI: `apple-ui-design`. Web UI: `ui-design`, `html`, and `css`; use `ui-notifications` for web feedback. CLI: `cli`.]
**Charter:** [the IDs of the entries in `docs/project/charter.md` that apply to the work, such as C01, or "None"]
**Branch or worktree:** [name and path]
**Base commit:** [commit]
**Final commit:** [commit, for a review or a test run. "None" for new code.]
**Files the agent can change:** [paths, or "None" for a review]
**Done when:** [the task result and tests planned for the milestone. Run tests when the owner requests them.]
**Stop and report when:** [the task is wrong, a file outside the list must change, or a check cannot run]
**Gaps:** Never guess. When the task does not give a fact, hand back **Question**. When the work is above your tier, hand back **Escalated** with a claim. The `docs-tasks` skill's `references/tiers.md` gives the claims.

## Hand-back (agent to coordinator)

**Agent:** [developer, reviewer, qa, security, or performance]
**Result:** [Done, Changes needed, Blocked, Stopped, Question, or Escalated]
**Gap:** [For Question and Escalated: a quote of 3 or more words from the task, in double quotes. The quoted text does not give the fact, or breaks the tier row. Else "None".]
**Question:** [For Question: one question. Else "None".]
**Claim:** [For Escalated: `Tier rule, row <number>` or `Test fails`. Else "None".]
**Evidence:** [For a `Test fails` claim: the test command and its output. Else "None".]
**Tested commit:** [commit]
**Changed files:** [paths, or "None". A reviewer always writes "None". The coordinator checks it with `git status --porcelain`.]

**Acceptance:** [For a Done task. One line for each acceptance test, each ID in **Covers**, and each **Controls** line that is not "None.".]

| Item | Test | Result |
| --- | --- | --- |
| [test name, such as test_saves_one_row] | [same] | [PASS, FAIL, or NOT RUN] |
| [ID, such as JAMES-004-R01] | [test name] | [PASS, FAIL, or NOT RUN] |
| [Controls: Data] | [test name] | [PASS, FAIL, or NOT RUN] |

**Checks:**

| Check | Command | Result |
| --- | --- | --- |
| [name] | `[command]` | [PASS, FAIL, BLOCKED, or NOT RUN] |

**Findings or defects:** [ID, area, severity, file and line, and one sentence each, or "None"]
**For other reviewers:** [area, file and line, and one sentence each, or "None"]
**Lessons:** [For each Blocking or Major finding that you fixed or confirmed: the stage, the cause, and the lesson fields. The `team-workflow` skill's `references/lessons.md` has the fields. Or "None".]
**Pattern entries:** [Each design choice and each entry in `docs/project/patterns.md` that you added or changed, with its ID and status, or "None"]
**Charter request:** [A rule in a skill or an agent file that does not fit this project, with your reason, or "None". You cannot change the charter. The coordinator decides.]
**Questions for the owner:** [each question, with your recommendation, or "None"]
