# Backups, restores, and undo

Read this file before a change to a live site, and when a change must be undone.

## Before each change

1. Make a host backup. On SiteGround, the owner makes an on-demand backup in Site Tools.
2. Export the database with WP-CLI to a folder outside `public_html`: `wp db export ~/backups/<site>-<YYYY-MM-DD-HHMM>.sql`.
3. Record both backups in the operations log.
4. For a change to files, also copy the folder that changes, such as one plugin folder, to the backups folder.

## Keep backups safe

1. Never put a backup in `public_html`. A file there can be downloaded by anyone.
2. Delete an old database export after the owner agrees. Database exports hold personal data.
3. Keep host backups for the time that the owner chose. Record that time in the site's documents.

## Restore

1. Restore only with the owner's approval.
2. Restore a single item first, when that is enough: an old plugin version, or one file.
3. A full restore replaces the content that changed after the backup, such as new orders and form entries. Tell the owner what will be lost before the restore.
4. After a restore, do the site checks, and record the restore in the operations log.

## Test the backups

Restore a backup to a staging copy one time each quarter, or after a host change. A backup that was never restored is not a known backup.
