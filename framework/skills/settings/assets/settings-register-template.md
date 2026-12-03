# Settings register

**Updated with commit:** [commit]

Save the copy as `docs/project/settings.md`. Replace each part in [square brackets]. Delete the examples and this line.
Do not put a secret value in this file.

## Index

| Key | Interface location | Scope |
| --- | --- | --- |
| `task.owner` | Task > Task settings > Ownership tab > Task owner | Account |
| `user.theme` | Page settings > Appearance > Light or dark | User |
| `APP_URL` | Environment variable: APP_URL | Deployment |

## task.owner

| Field | Value |
| --- | --- |
| Interface location | Task > Task settings > Ownership tab > Task owner |
| Label | Task owner |
| Purpose | Sets the person who gets the task's alerts. |
| Scope | Account |
| Type and values | A user in the same account |
| Default | The person who created the task |
| Who can change it | Task owner, account administrator |
| Precedence | None |
| Takes effect | After Save |
| Storage | `tasks.owner_id` |
| Security | Logged in the audit record |
| Links | JAMES-004-R02, JAMES-004-Q05, user guide "Change the task owner" |

## user.theme

| Field | Value |
| --- | --- |
| Interface location | Page settings > Appearance > Light or dark |
| Label | Light or dark |
| Purpose | Sets the color theme for this user. |
| Scope | User, with a Device value that comes first when set |
| Type and values | System, Light, or Dark |
| Default | System |
| Who can change it | Each user |
| Precedence | Device, then user, then System |
| Takes effect | At once |
| Storage | `user_meta.theme`; local storage `theme` for the device value |
| Security | None |
| Links | JAMES-002-R05, the `ui-design` skill theme switch |

## APP_URL

| Field | Value |
| --- | --- |
| Interface location | Environment variable: APP_URL |
| Label | None |
| Purpose | The address that users open. The product uses it in links and emails. |
| Scope | Deployment |
| Type and values | An HTTPS URL, with no trailing slash |
| Default | None. The product does not start without it. |
| Who can change it | Operators |
| Precedence | None |
| Takes effect | After a restart |
| Storage | Environment |
| Security | None |
| Links | `INSTALL.md` Configuration section |
