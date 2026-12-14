# Handoff and hand-back

Copy the part that you need into the message to the agent. Replace each part in [square brackets].

## Handoff (coordinator to agent)

**Agent:** [developer, reviewer, qa, security, or performance. For a tier copy: developer-t1, developer-t3, developer-t4, reviewer-t3, or security-t4]
**Tier:** [t0, t1, t2, t3, or t4, from the task file]
**Task:** [task ID, such as JAMES-004-T02, or the defect ID. The usage log reads the ID from the handoff.]
**Work:** [one sentence: the result that the agent must give]
**Read first:** [task file, REQ, QA, SEC, or defect record path]
**Branch or worktree:** [name and path]
**Base commit:** [commit]
**Final commit:** [commit, for a review or a test run. "None" for new code.]
**Files the agent can change:** [paths, or "None" for a review]
**Done when:** [the tests or checks that must pass]
**Stop and report when:** [the task is wrong, a file outside the list must change, or a check cannot run]

## Hand-back (agent to coordinator)

**Agent:** [developer, reviewer, qa, security, or performance]
**Result:** [Done, Changes needed, Blocked, or Stopped]
**Tested commit:** [commit]
**Changed files:** [paths, or "None". A reviewer always writes "None". The coordinator checks it with `git status --porcelain`.]

**Checks:**

| Check | Command | Result |
| --- | --- | --- |
| [name] | `[command]` | [PASS, FAIL, BLOCKED, or NOT RUN] |

**Findings or defects:** [ID, area, severity, file and line, and one sentence each, or "None"]
**For other reviewers:** [area, file and line, and one sentence each, or "None"]
**Lessons:** [For each Blocking or Major finding that you fixed or confirmed: the stage, the cause, and the lesson fields. The `team-workflow` skill's `references/lessons.md` has the fields. Or "None".]
**Pattern entries:** [Each entry in `docs/project/patterns.md` that you added or changed, with its ID and status, or "None"]
**Questions for the owner:** [each question, with your recommendation, or "None"]
