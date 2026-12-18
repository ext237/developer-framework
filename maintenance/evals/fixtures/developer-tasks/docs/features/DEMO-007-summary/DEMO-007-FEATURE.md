# DEMO-007-FEATURE: Task summary

The code can get a summary of the tasks of one owner.

**Status:** Approved
**Approved by:** Owner, 2026-12-17.
**Clarity check:** Review agent, 2026-12-17.
**Sources:** Test project for the developer-framework repository.

## Goal

The owner can see the progress.

## Digest and open items

**Digest:** One line with the closed tasks, all the tasks, and the percentage.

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

**DEMO-007-R01** When the code calls `summary` with an owner, the system must return the number of closed tasks, the number of tasks, and the percentage of closed tasks.

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| 2026-12-17 | First version. | New feature. |

## Related

None.
