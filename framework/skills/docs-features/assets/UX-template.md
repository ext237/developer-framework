# PROJ-000-UX: Feature name

[One sentence: the screens and the user flow of the feature, for the developer and the reviewer.]

**Status:** Draft
**Approved by:** Not approved.

Replace `PROJ-000` with the feature ID, and `Feature name` with the feature's name. Save the copy as `PROJ-000-UX.md` in the feature folder. Delete this line.

## Screens and flows

**PROJ-000-U01** Name of the screen or flow.

**Supports:** PROJ-000-R01
**Mockup:** [Description of the image](mockup-file.png)

1. The user does an action. The screen shows a result.
2. The user does the next action. The screen shows the next result.

**States:**

| State | The screen shows |
| --- | --- |
| Empty | Text and the next action. |
| Loading | A loading indicator. |
| Normal | The data. |
| Error | The error text and the recovery action. |
| No permission | The refusal text. |

**Interactions:**

| Control | Trigger | Rules | Feedback | Loops and modes |
| --- | --- | --- | --- | --- |
| Save button | The user selects Save. | Check the fields, then save the record. | Busy state at once. Then the result, with pattern PROJ-P01 from `docs/project/patterns.md`. | None. |

**Accessibility:** Focus order, keyboard actions, and names for icon-only controls.
