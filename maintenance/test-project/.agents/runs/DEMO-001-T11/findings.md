# Findings: DEMO-001-T11

**Reviewed commit:** a90e6d2
**Reviewers:** reviewer, security
**Fix commit:** c4471b8

## Findings

| ID | Area | Severity | File and line | Finding | Found by | Lesson | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | Correctness | Major | `src/tasklog/app.py:26` | `close` lets any user close a task. It does not check the owner. | reviewer | Build / Ignored rule | Fixed |

## Verification

| Finding | Verified by | Commit | Result |
| --- | --- | --- | --- |
| F1 | reviewer | c4471b8 | Fixed |
