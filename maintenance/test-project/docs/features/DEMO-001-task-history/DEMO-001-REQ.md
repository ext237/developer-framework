# DEMO-001-REQ: Task history

**Status:** Approved
**Approved by:** Owner, 2026-12-04.
**Sources:** Test project for the developer-framework repository.

## Goal

A user can see when each task changed status, so the user can find out what happened to a task.

## Scope

**Included:**

- A history row for each status change.

**Not included:**

- Changes to the title.

## Requirements

Each task has an owner: the user name that `add` receives.

**DEMO-001-R01** When the status of a task changes, the system must save a history row. The row has the task title, the old status, the new status, and the time in UTC. The time is in ISO 8601 format with "Z", such as `2026-12-13T18:00:00Z`.

**DEMO-001-R02** When `close` is called for a task that is already closed, the system must not save a history row.

**DEMO-001-R03** [security] Only the owner of a task can read the history rows of that task.

## Dependencies

- None.

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| 2026-12-13 | DEMO-001-R01: added the time format, ISO 8601 with "Z". | R01 gave no format. QA case DEMO-001-Q03 expected ISO 8601, and the first code used a different format. |
