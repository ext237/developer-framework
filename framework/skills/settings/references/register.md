# Settings register

**Goal:** a writer can build the user guide from the register, and a developer can build the setting from it, with no other source.

## Fields

Give each setting a heading with its key, then these fields, in this order:

| Field | Give | Example |
| --- | --- | --- |
| Interface location | The exact path that a user follows, with ` > ` between the steps | `Task > Task settings > Ownership tab > Task owner` |
| Label | The label that the interface shows | Task owner |
| Purpose | What the setting changes, in one sentence | Sets the person who gets the task's alerts. |
| Scope | Deployment, site, account, user, or device | Account |
| Type and values | The value type, the allowed values, and the units | A user in the same account |
| Default | The value before anyone changes it | The person who created the task |
| Who can change it | The roles that can read it and change it | Task owner, account administrator |
| Precedence | Which scope wins when more than one scope sets it | None |
| Takes effect | At once, after Save, or after a restart | After Save |
| Storage | Where the value is kept | `tasks.owner_id` |
| Security | Sensitive data, audit records, and sessions or caches that the change affects | Logged in the audit record |
| Links | Requirement IDs, test IDs, and the user guide section | JAMES-004-R02, JAMES-004-Q05 |

Write "None" when a field does not apply. Do not leave a field empty.

## Interface location rules

1. Start at a place that the user always sees, such as the main menu or the account menu.
2. Use the visible label of each step: menu items, pages, tabs, sections, and the control.
3. Name the control type when the label alone is not clear: `Ownership tab`, `Notifications section`.
4. When a setting is in two places, give both. The register keeps one entry, with one stored value.
5. When the interface changes, update the path in the same change.
6. For a setting with no interface, write `Environment variable: NAME`, `Configuration file: path > key`, or `Command: command`.

## Scopes

| Scope | Who changes it | Usual storage |
| --- | --- | --- |
| Deployment | An operator | Environment variables or deployment configuration |
| Site | An administrator | Protected application settings |
| Account | An account administrator | Data for each account or tenant |
| User | Each user | Data for each user |
| Device | The user, on one device | Local storage on the device |

1. When the same setting exists at more than one scope, state the order. Such as: "User, then account, then site default."
2. A rule that an administrator marks as required cannot be changed at a lower scope.
3. Do not use device storage for a permission or a security rule. The server holds those.

## Native schemas

When the platform defines settings in code, the register links to that code. It does not copy the type rules.
Examples: a WordPress `register_setting()` call, a Laravel `config/` file, a .NET options class, or a JSON schema.

## Changes

1. A new key, a renamed key, or a changed value format needs a migration. Record it in the Links field.
2. Mark a removed setting `[retired]`. Keep the entry, with the release that removed it.
