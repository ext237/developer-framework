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

**PROJ-000-R01** When `<trigger>`, the `<system>` must `<response>`.

- Example: the exact input, and the exact result.

**PROJ-000-R02** [security] If `<unwanted condition>`, then the `<system>` must `<response>`.
**Why:** The reason for this rule, and its source.

## Slices

1. **Walking skeleton:** the thinnest result from start to end. PROJ-000-R01.
2. **Next result:** PROJ-000-R02.

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| YYYY-MM-DD | First version. | New feature. |

## Related

References only. These are not work for this feature.

| Document | Type | Relation |
| --- | --- | --- |
| [PROJ-001-FEATURE](../PROJ-001-short-name/PROJ-001-FEATURE.md) | Depends on | One sentence: how it is related. |
