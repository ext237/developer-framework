# Destructive work and files

1. Show what will change before the change: the paths, or the number and kind of records.
2. Give `--dry-run`. It prints the same plan and changes nothing: no writes, no network calls, no messages.
3. Require confirmation or `--yes` for work that cannot be undone.
4. Resolve each path, then check that it is inside the allowed folder. Reject `..` and unexpected symbolic links.
5. Refuse to run a delete on an empty or root path, such as `/` or `$HOME`.
6. Write a new file next to the target, then rename it over the target. A stopped command leaves the old file whole.
7. Keep a backup or a trash folder for deletes when the data matters, and say where it is.
8. Stop at the first error in a batch, or report each failed item. Never report success for a partial batch.
9. Write the steps to recover from a partial run.
10. Use the operating system's folders for data: XDG folders on Linux, `~/Library/Application Support` and `~/Library/Caches` on macOS, `%LOCALAPPDATA%` on Windows.
11. Never write logs or data inside the install folder or the source tree.
