# Findings: [task ID or branch]

The coordinator keeps this file. Reviewers hand back their findings, and the coordinator copies each finding here.
Save the file as `.agents/runs/[task ID]/findings.md`. Replace each part in [square brackets].

**Reviewed commit:** [commit]
**Reviewers:** [such as reviewer, security, performance]
**Fix commit:** [commit, or "None yet"]

## Findings

One row for each finding, after the coordinator removes duplicates. Number the findings in one series for all areas.

| ID | Area | Severity | File and line | Finding | Found by | Lesson | Disposition | Evidence | Action | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | Correctness | Blocking | `src/export.py:42` | The `limit` value goes to the query without a range check. | reviewer, security | Build / Ignored rule | Real | `requirements.md:18`; `tests/export_test.py::test_limit` | Fix | Open |
| F2 | Performance | Advisory | `src/report.py:88` | One query for all rows was 4 times faster in the benchmark. Run: `.agents/runs/[task ID]/performance/`. | performance | None | Real | `.agents/runs/[task ID]/performance/` | Owner decides | Open |

Area: Correctness, Security, Performance, Tests, or Documents.
Severity: Blocking, Major, Minor, or Advisory. The `code-review` skill's `references/findings.md` gives each meaning.
Advisory: recorded in this file only. No notice, no task, and no change, unless the owner asks.
Lesson: the stage and the cause for a Blocking or Major finding, or "None". The `team-workflow` skill's `references/lessons.md` gives each value.
Disposition: Real, Not real, By design, or Unconfirmed. Use the meanings in the `code-review` skill's `references/findings.md`. Every finding gets a disposition before action.
Evidence: name the checked code path and the requirement, design decision, project rule, test, or other source that supports the disposition. Not real and By design findings require evidence. Unconfirmed findings record what was checked and what remains unknown.
Action: Fix, no change, document decision, investigate, escalate, or Task, as applicable.
Status: Open, Fixed, Accepted, or Task. Status records lifecycle; it does not replace Disposition. Task means that the owner made a new task for the finding.

## For other reviewers

The lines that a reviewer wrote for a different area. The coordinator gives each line to the owner of that area.

| From | To | File and line | Note |
| --- | --- | --- | --- |
| [reviewer] | [security] | [`src/upload.py:12`] | [one sentence] |

## Verification

| Finding | Verified by | Commit | Result |
| --- | --- | --- | --- |
| F1 | reviewer | [commit] | Fixed |
