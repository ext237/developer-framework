---
name: settings
description: Settings and configuration - the settings register in docs/project/settings.md, setting scopes, defaults, who can change a setting, where users find it in the interface, deployment configuration, environment variables, and secrets. Use when adding, changing, removing, or reviewing a setting, an option, a preference, or a configuration value. The Settings page layout is in the ui-navigation skill.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Settings

**Goal:** each setting has one owner, one place to change it, and a safe default. One register entry tells users, operators, and developers all they need.

## The register

Keep one register: `docs/project/settings.md`. Use [assets/settings-register-template.md](assets/settings-register-template.md).
Give each setting one entry. The first field is the interface location, the exact path that a user follows:

```text
User settings > Password
Page settings > Appearance > Light or dark
Task > Task settings > Ownership tab > Task owner
```

The user guide and the administration guide copy these paths. Use the labels exactly as the interface shows them.
For a setting with no interface, write where an operator sets it: `Environment variable: APP_URL`.

## Always apply

1. Do not add a setting without an entry in the register. Add the entry in the same change as the code.
2. Give each setting a stable key. Do not rename a key without a migration.
3. Give each setting a scope: deployment, site, account, user, or device. Add only the scopes that the product needs.
4. A lower scope cannot weaken a higher-scope rule. A user cannot turn off a security policy that an administrator set.
5. Give each setting a safe default. When a value is not valid, reject it. Do not use a less safe value in its place.
6. Check the permission for each read and each write on the server. A hidden control is not a permission check.
7. Never put a secret value in the register, a sample file, a log, or a settings response.
8. When a setting changes, update the register, the user or administration guide, and `INSTALL.md` in the same change.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Writing or reviewing a register entry, scopes, precedence | [references/register.md](references/register.md) |
| Environment variables, configuration files, secrets, startup checks | [references/deployment.md](references/deployment.md) |
| The Settings page: where to put it, tabs or sections, controls, saving | The `ui-navigation` skill's `references/settings-page.md` |
| Testing and reviewing settings | [references/review.md](references/review.md) |
