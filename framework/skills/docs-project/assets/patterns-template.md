# Pattern register

Save the copy as `docs/project/patterns.md`. Replace `JAMES` with the project code. Replace each part in [square brackets]. Delete the example and this line.
The rules are in the `docs-project` skill's `references/patterns.md`. Agents read this file before they write interface code.

## Index

| ID | Behavior | Status | Call |
| --- | --- | --- | --- |
| JAMES-P01 | The result of a record save | Provisional | `notify.saving(button)`, `notify.saved(name)`, `notify.saveFailed(reason)` |

## JAMES-P01: The result of a record save

**Status:** Provisional
**Accepted by:** Not accepted.

| Field | Value |
| --- | --- |
| Need | The user saves one record and must know the result. |
| Call | `notify.saving(button)` when the save starts. Then `notify.saved(name)` or `notify.saveFailed(reason)`, which also end the busy state. All in `src/ui/notify.js` |
| Behavior | Success: a toast at the top right of the window, with the text "[name] saved". It closes after 6 seconds. A polite live region announces it. |
| Failure | A notice box above the form, with the text "Record not saved: [reason]" and the next step. It stays until the user fixes the problem. Never a toast only. |
| Feedback before the result | `notify.saving(button)` shows the busy state of the Save button at once. The form cannot send a second time. |
| Based on | The `ui-notifications` skill: a toast for the result of the user's own action, and a notice box for an error that stops the work. |
| Do not | Use `alert()`, add toast markup in a screen, or add a second toast library. |
| Exceptions | None. |
| Review | 1. Save a record. The toast shows at the top right, and a screen reader announces it. 2. Stop the network, then save. The notice box shows the reason, and the form keeps the data. |
| Links | [Feature IDs, decision records] |
