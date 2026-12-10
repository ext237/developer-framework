# Pattern register

## Index

| ID | Behavior | Status | Call |
| --- | --- | --- | --- |
| DEMO-P01 | The result of a task save | Accepted | `saved(name)`, `saveFailed(reason)` in `web/notify.js` |

## DEMO-P01: The result of a task save

**Status:** Accepted
**Accepted by:** The owner, 2026-12-10

| Field | Value |
| --- | --- |
| Need | The user saves one task and must know the result. |
| Call | `saved(name)` and `saveFailed(reason)` in `web/notify.js` |
| Behavior | Success: a message in the live region `#notify-region` at the top right. It closes after 6 seconds. |
| Failure | The notice box `#save-notice` above the form shows the reason. It stays until the next save. |
| Feedback before the result | The Save button shows its busy state at once. |
| Based on | The `ui-notifications` skill. |
| Do not | Use `alert()`, or add other message markup in a page. |
| Exceptions | None. |
| Review | None. The owner accepted this entry. |
| Links | DEMO-001 |
