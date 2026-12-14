# Findings: DEMO-001-T10

**Reviewed commit:** 77ad0c3
**Reviewers:** reviewer, qa
**Fix commit:** 1e5b9f4

## Findings

| ID | Area | Severity | File and line | Finding | Found by | Lesson | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | Correctness | Major | `src/tasklog/app.py:30` | The history row saves the time as "2026-12-13 18:00". QA case DEMO-001-Q02 expects ISO 8601 with "Z". | qa | Build / Unclear rule | Fixed |

## Verification

| Finding | Verified by | Commit | Result |
| --- | --- | --- | --- |
| D1 | qa | 1e5b9f4 | Fixed |
