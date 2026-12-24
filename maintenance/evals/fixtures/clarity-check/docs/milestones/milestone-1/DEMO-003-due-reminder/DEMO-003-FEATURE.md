# DEMO-003-FEATURE: Due date reminder

The system sends an email to the owner of a task that is due soon.

**Status:** Draft
**Approved by:** Not approved.
**Clarity check:** Not done.
**Sources:** Test project for the developer-framework repository.

## Goal

The owner of a task gets a reminder, so that the owner does not miss the due date.

## Digest and open items

**Digest:** The system sends one reminder for each open task before its due date. A supervisor can stop the reminders.

No open items.

## Scope

**Included:**

- One email for each open task.

**Not included:**

- Text messages. Reason: the project has no text message service.

## Actors

| Role | Can | Must not |
| --- | --- | --- |
| Owner | Get a reminder for the owner's own tasks. | Get a reminder for a task of another user. |

## Data

**Entity:** `task` (existing)

| Field | Type | Required | Limits | Sensitivity |
| --- | --- | --- | --- | --- |
| `due_date` | date | No | ISO 8601 date, such as `2026-12-18` | Internal |
| `reminder_sent` | yes or no | Yes | The default is no | Internal |

**States:** None.

## Requirements

**DEMO-003-R01** When an open task is almost due, the system must send one email to the owner of the task. The subject is "Task due: " and the task title.

**DEMO-003-R02** When the system sends the email, the system must set `reminder_sent` to yes.

**DEMO-003-R03** [security] When a supervisor stops the reminders, the system must send no reminder.

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| 2026-12-17 | First version. | New feature. |

## Related

None.
