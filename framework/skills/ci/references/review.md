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
- The workflow runs the secret scan as a required check, with the command in the `team-workflow` skill's `references/ci.md`. The project cannot turn off the scan.

When the change adds or changes an AI review of pull requests, also check these items. The rules are in [ai-review.md](ai-review.md).

- The owner approved the AI reviewer. For client code, the client allows it.
- The review instructions are in a file in the repository. They give the `code-review` priorities, not style.
- The AI review job is a required status check. The job has no `if:` condition that can skip it.
- A missing or empty result fails the check. Only a Blocking finding fails a complete review, unless `AGENTS.md` says otherwise.
- The reviewer gets only read tools and the inline comment tool. It cannot change files or push commits.
- The workflow does not use `pull_request_target` to get secrets for fork pull requests.
- `AGENTS.md` says whether administrators can bypass the check.
