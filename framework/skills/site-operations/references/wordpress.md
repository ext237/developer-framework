# WordPress health checks and updates

Read this file before you check or update a live WordPress site. Each command runs over SSH in the site's folder. Add `--path=<site path>` when the command does not run in that folder.

## Health check (read-only)

| Check | Command |
| --- | --- |
| WordPress version, and available updates | `wp core version` and `wp core check-update` |
| Plugins and themes with updates | `wp plugin list --update=available` and `wp theme list --update=available` |
| Core files not changed | `wp core verify-checksums` |
| Plugin files not changed (WordPress.org plugins) | `wp plugin verify-checksums --all` |
| Site addresses | `wp option get home` and `wp option get siteurl` |
| Scheduled events that are late | `wp cron event list` |
| Admin users | `wp user list --role=administrator` |
| PHP version | `php -v` |

Report each result. Tell the owner at once about each of these findings:

1. A changed core file.
2. An admin user that the owner does not know.
3. A plugin with a security update.

## Update procedure

1. Make the backup in [backups.md](backups.md). Record its location.
2. Get the owner's approval for the list of updates.
3. Update on staging first, when the site has staging. Do the site checks there.
4. On the live site, update one item at a time:
    - `wp plugin update <slug>`, then the site checks.
    - `wp theme update <slug>`, then the site checks.
    - `wp core update`, then `wp core update-db`, then the site checks.
5. Record the old version and the new version of each item.
6. When a check fails, undo the last update: `wp plugin install <slug> --version=<old version> --force`. Then do the site checks again, and tell the owner.
7. Clear the cache after the updates.

Do not update a plugin that has a paid license and no license key on the site. Tell the owner.

## Site checks

Do these after each change:

1. The home page loads with status 200, and has no PHP error text.
2. One page of each main type loads: a page, a post, and a product page or a store page.
3. Each form sends, such as the contact form. Use a test message. The email arrives.
4. The store checkout opens, when the site has a store. Do not place a real order.
5. The admin dashboard opens.
6. The error log has no new errors since the change.

## Commands that need approval for each use

`wp db reset`, `wp db drop`, `wp db import`, `wp site empty`, `wp user delete`, `wp plugin delete`, `wp search-replace` without `--dry-run`, and `rm` in the site folder. Show the owner the exact command first.
