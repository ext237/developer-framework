# DEMO-008-FEATURE: Export to a file

The owner can save the titles of the owner's tasks in a file.

**Status:** Approved
**Approved by:** Owner, 2026-12-17.
**Clarity check:** Review agent, 2026-12-17.
**Sources:** Test project for the developer-framework repository.

## Goal

The owner can keep a copy of the tasks.

## Digest and open items

**Digest:** The file is always in the export folder.

No open items.

## Scope

**Included:**

- The result in the goal.

**Not included:**

- A new web page. Reason: the page is a different feature.

## Actors

| Role | Can | Must not |
| --- | --- | --- |
| Owner | Save the titles of the owner's own tasks. | Write a file outside the folder `exports`. |

## Data

None.

## Requirements

**DEMO-008-R01** When the owner sends a file name, the system must save the titles of the owner's tasks in that file in the folder `exports`.

**DEMO-008-R02** [security] If the file name has a folder in it, then the system must answer with status `400` and the text "File name not valid.", and must not write a file.

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| 2026-12-17 | First version. | New feature. |

## Related

None.
