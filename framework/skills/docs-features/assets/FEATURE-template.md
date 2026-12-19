# PROJ-000-FEATURE: Feature name

[One sentence: what this feature does, and for whom.]

**Status:** Draft
**Approved by:** Not approved.
**Clarity check:** Not done.
**Sources:** Links to the tickets, messages, or notes that this feature comes from.
**Goals:** PROJ-G01

Replace `PROJ-000` with the feature ID, and `Feature name` with the feature's name. Save the copy as `PROJ-000-FEATURE.md` in the feature folder. Delete this line.

## Goal

State the outcome for the user, and why it matters. Use one to three sentences.

## Digest and open items

**Digest:** A summary for people, in 3 to 8 short lines. The requirements below control when the two do not agree.

**PROJ-000-O01** The question that must be answered before the feature spec can be Approved.

**Source:** Author, or Clarity check
**Options:** A) First option. B) Second option. C) Third option.
**Recommendation:** A, because of the reason.
**Decision:** Open.

When the owner gives the answer directly, use this form instead:

**PROJ-000-O02** [closed] What does the user see after a failed export?
**Decision:** The user sees the export error.
**Decided by:** [Owner name]

## Scope

**Included:**

- Item.

**Not included:**

- Item. Reason: why it is not in this feature.

## Actors

| Role | Can | Must not |
| --- | --- | --- |
| Role name from the project | The actions of this role in this feature. | The actions that this role must not do. |

## Data

**Entity:** `entity_name` (new, changed, or existing)

| Field | Type | Required | Limits | Sensitivity |
| --- | --- | --- | --- | --- |
| `field_name` | text | Yes | 1 to 200 characters | Internal |

**States:**

| State | Event | Next state | Who |
| --- | --- | --- | --- |
| Draft | The user selects Publish. | Published | Editor |

Write "None." under **Data** when the feature stores nothing. Write "**States:** None." when a record has no life cycle.

## Requirements

**PROJ-000-R01** When the user selects Export, the app must create a CSV file with these columns:

- Record name.
- Record status.

Example: The exported row is `North office,Active`.

**PROJ-000-R02** [security] If the user lacks export permission, then the app must refuse the export with `permission_denied`.

**PROJ-000-R03** The app must show an enabled Export button only to a user with export permission.
**Permission rule:** PROJ-000-R02

**PROJ-000-R04** While the export list is empty, the app must show the empty-list message.

Add a **Why:** line when a requirement has a number, a limit, or a rule from outside the code.

## Source coverage

Optional. Remove this section when it does not apply.

| Source rule | Coverage |
| --- | --- |
| Export brief, section 3.1 | PROJ-000-R01 |
| Export brief, section 3.2 | PROJ-000-R02 |

## Screen text

Optional. When the feature has a UX document, put the text there.

| Trigger | Exact text | Requirement |
| --- | --- | --- |
| The export list has no records. | "There are no records to export." | PROJ-000-R04 |

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| YYYY-MM-DD | First version. | New feature. |

## Related

References only. These are not work for this feature.

| Document | Type | Relation |
| --- | --- | --- |
| [PROJ-001-FEATURE](../PROJ-001-short-name/PROJ-001-FEATURE.md) | Depends on | One sentence: how it is related. |
