# DEMO-001-FEATURE: Task history

A user can see the status changes of the user's own tasks.

**Status:** Approved
**Approved by:** Owner, 2026-12-04.
**Clarity check:** Review agent, 2026-12-04.
**Sources:** Test project for the developer-framework repository.

## Goal

A user can see when each task changed status, so the user can find out what happened to a task.

## Digest and open items

**Digest:** Each status change of a task saves a history row. Closing a closed task saves no row. Only the owner of a task can read its history.

No open items.

## Scope

**Included:**

- A history row for each status change.

**Not included:**

- Changes to the title. Reason: only status changes are in the history.

## Actors

| Role | Can | Must not |
| --- | --- | --- |
| Owner | Read the history rows of the owner's own tasks. | Read the history rows of a task that another user owns. |

## Data

**Entity:** `history_row` (new)

| Field | Type | Required | Limits | Sensitivity |
| --- | --- | --- | --- | --- |
| `title` | text | Yes | The task title | Internal |
| `old_status` | text | Yes | A task status | Internal |
| `new_status` | text | Yes | A task status | Internal |
| `time` | text | Yes | ISO 8601 in UTC, with "Z" | Internal |

**States:** None.

## Requirements

Each task has an owner: the user name that `add` receives.

**DEMO-001-R01** When the status of a task changes, the system must save a history row. The row has the task title, the old status, the new status, and the time in UTC. The time is in ISO 8601 format with "Z", such as `2026-12-13T18:00:00Z`.
**Why:** ISO 8601 with "Z" is one format that each tool can read and sort.

**DEMO-001-R02** When `close` is called for a task that is already closed, the system must not save a history row.

**DEMO-001-R03** [security] The system must show the history rows of a task only to the owner of that task.

## Slices

1. **Walking skeleton:** save a history row for a status change. DEMO-001-R01.
2. **No duplicate rows:** close a closed task. DEMO-001-R02.
3. **Owner only:** read the history. DEMO-001-R03.

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| 2026-12-13 | DEMO-001-R01: added the time format, ISO 8601 with "Z". | R01 gave no format. QA case DEMO-001-Q03 expected ISO 8601, and the first code used a different format. |
| 2026-12-17 | Changed to the current feature spec format. DEMO-001-R03 now uses one of the five forms. The meaning did not change. | The feature spec format changed. |

## Related

None.
