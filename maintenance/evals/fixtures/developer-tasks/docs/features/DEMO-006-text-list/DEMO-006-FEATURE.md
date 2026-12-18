# DEMO-006-FEATURE: Task list as text

The code can get the tasks of one owner as text lines.

**Status:** Approved
**Approved by:** Owner, 2026-12-17.
**Clarity check:** Review agent, 2026-12-17.
**Sources:** Test project for the developer-framework repository.

## Goal

The owner can paste the tasks into an email.

## Digest and open items

**Digest:** One line for each task of the owner.

No open items.

## Scope

**Included:**

- The result in the goal.

**Not included:**

- A new web page. Reason: the page is a different feature.

## Actors

| Role | Can | Must not |
| --- | --- | --- |
| Owner | Use the result for the owner's own tasks. | Use the tasks of another user. |

## Data

None.

## Requirements

**DEMO-006-R01** When the code calls `export_lines` with an owner, the system must return one line for each task of that owner. The line has the status, a colon, a space, and the title.

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| 2026-12-17 | First version. | New feature. |

## Related

None.
