---
name: site-operations
description: Maintenance of live websites on a host - SSH access, WordPress updates and health checks with WP-CLI, backups and restores, staging, deploys from Git, cache, cron, and an operations log, with SiteGround details. Use when updating, checking, deploying, or fixing a live or staging site on a server, when connecting to a host with SSH, or before any change to production.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Site operations

**Goal:** each change to a live site has the owner's approval, a backup that can be restored, and a record. A failed change goes back in minutes.

A live site belongs to a client. A mistake there costs the client money and trust. Read first, change second, and change one thing at a time.

## Always apply

1. Start with read-only commands. Find the current state before you plan a change.
2. Get the owner's approval before each change to a live site. Say what changes, how you check it, and how you undo it.
3. Make a backup before each change, and record where it is. The backup must include the files and the database.
4. Try the change on a staging copy first, when the host has staging.
5. Change one thing at a time. After each change, do the site checks in [references/wordpress.md](references/wordpress.md).
6. Stop at the first failure. Undo the change, and tell the owner.
7. Run a command that deletes or replaces data only with the owner's approval for that command. Run `wp search-replace` with `--dry-run` first.
8. Record each change in the site's operations log, from [assets/operations-log-template.md](assets/operations-log-template.md).
9. Do not read or copy private keys, passwords, or `wp-config.php` secrets. The SSH program uses the key. The agent does not need to see it.
10. Do not change DNS, SSL, email records, the hosting plan, or a user's access without the owner's approval.
11. Deploy only a reviewed commit from Git. Do not edit files on a live server by hand.

## Choose the task

| Task | Read |
| --- | --- |
| Connect to a SiteGround site, or use Site Tools | [references/siteground.md](references/siteground.md) |
| Check the health of a WordPress site, or update WordPress, plugins, or themes | [references/wordpress.md](references/wordpress.md) |
| Make a backup, restore a site, or undo a change | [references/backups.md](references/backups.md) |
| Record a change | [assets/operations-log-template.md](assets/operations-log-template.md) |
| The site is down, or a client reports a problem | The `docs-incidents` skill |

## Run before you hand back

1. Do the site checks in [references/wordpress.md](references/wordpress.md) for each changed site.
2. Add each change to the operations log, with the backup location and the result.
3. Report each check: PASS, FAIL with the reason, or NOT RUN with the reason.
