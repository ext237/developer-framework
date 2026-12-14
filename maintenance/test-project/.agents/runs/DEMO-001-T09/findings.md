# Findings: DEMO-001-T09

**Reviewed commit:** 4f1c2a7
**Reviewers:** reviewer
**Fix commit:** 9b03e11

## Findings

| ID | Area | Severity | File and line | Finding | Found by | Lesson | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | Correctness | Blocking | `src/tasklog/app.py:17` | `add` accepts an empty title and an owner of any length. No check at the boundary. | reviewer | Build / Ignored rule | Fixed |
| F2 | Documents | Minor | `README.md:3` | The README does not name the `add` function. | reviewer | None | Fixed |

## Verification

| Finding | Verified by | Commit | Result |
| --- | --- | --- | --- |
| F1 | reviewer | 9b03e11 | Fixed |
| F2 | reviewer | 9b03e11 | Fixed |
