# Review checks

Use these checks when a change adds, upgrades, or removes a dependency, or changes a workflow file.

- Each new or upgraded dependency has a dependency report and the owner's approval, with a name and a date.
- The version is exact. At the time of the request, the version was the latest stable release, and 7 days old or older.
- The lock file changed with the manifest. No unrelated dependency changed.
- Install scripts are off, or the report explains them.
- The audit command ran on the reviewed commit. No open advisory has severity high or critical.
- Each `uses:` line in a workflow has a full commit SHA and a version comment.
- Each workflow sets `permissions`. No job has more permissions than it needs.
- No `${{ github.event.* }}` value is in a `run:` script.
- No install command pipes a download into a shell.
- A container image is pinned by digest.
