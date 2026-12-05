# Review checks

Use these checks when a change adds or changes a CI workflow file.

- The owner approved the workflow change.
- The workflow runs the same check commands as `AGENTS.md`.
- Dependencies install from the lock file.
- Each action is pinned to a full commit SHA, with a version comment.
- The workflow sets `permissions`. No job has more permissions than it needs.
- No job that runs branch or fork code has production credentials.
- No `pull_request_target` workflow checks out the pull request code.
- No `${{ github.event.* }}` value is in a `run:` script.
- Each job has `timeout-minutes`.
- The cache key comes from the lock file. No secret is in a cache.
- Each check is a required status check, or `AGENTS.md` says that the platform cannot block the merge.
- The workflow ran on the reviewed commit, and the result is recorded.
