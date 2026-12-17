# PROJ-000-SEC: Feature name

[One sentence: the security tests for the feature, for the security agent and the owner.]

**Status:** Draft
**Approved by:** Not approved.

Replace `PROJ-000` with the feature ID, and `Feature name` with the feature's name. Save the copy as `PROJ-000-SEC.md` in the feature folder. Delete this line.

## Threat summary

**Protected data:** What an attacker wants.
**Actors:** Who uses the feature, and who must not.
**Trust boundaries:** Where untrusted input enters.
**Permitted test scope:** The systems and accounts that testers can use.

## Cases

**PROJ-000-S01** Short name of the misuse attempt.

**Covers:** PROJ-000-R02
**Source:** feature spec, or Code at commit `abc1234`
**Type:** Manual, or Automated (`tests/path/file`, `test name`)
**Preconditions:** The attacker's role, the data, and the start state.

1. Do the first action.
2. Do the next action.

**Expected:** The exact refusal, and what must not change.

## Not tested

| Area | Reason |
| --- | --- |
| Rate limits | Example: the feature has no login or form. |

## Findings

| Finding | Case | Impact | Recommendation | Defect | Status |
| --- | --- | --- | --- | --- | --- |
| One-line summary. | PROJ-000-S01 | What an attacker can do. | The fix. | Link | Open |

## Results

One row for each run of each case. Add new rows at the end. The `definition-of-done` skill explains the cleanup and the reviews.

| Case | Date | Commit | Result | Duration | Run | Defect |
| --- | --- | --- | --- | --- | --- | --- |
| PROJ-000-S01 | YYYY-MM-DD | `abc1234` | NOT RUN | 0.0 s | `.agents/runs/[folder]` | None |
