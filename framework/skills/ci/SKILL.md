---
name: ci
description: Rules to write and change CI workflow files, such as GitHub Actions files in .github/workflows/. Covers triggers, permissions, secrets, pinned actions, caches, time limits, the checks that block a merge, and an AI reviewer for pull requests. Use when a task adds or changes a CI workflow, adds an AI code review to pull requests, a CI job fails because of the workflow, or a review includes a workflow file. To read CI results, use the team-workflow skill.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# CI

**Goal:** each change runs the project's checks automatically. A failed check stops the merge. A workflow cannot leak secrets or run code that nobody approved.

CI (continuous integration) is a service that runs the checks on each push and pull request, such as GitHub Actions.
The examples use GitHub Actions. Apply the same rules to other CI services.

## Always apply

1. Ask the owner before you add or change a workflow file.
2. Run the same commands in CI that the agents run locally. Take them from the skills and from `AGENTS.md`. Do not write a second set of checks.
3. Install dependencies from the lock file. Use the CI commands in the `dependencies` skill.
4. Pin each action to a full commit SHA. Use the `dependencies` skill's `references/github-actions.md`.
5. Set `permissions: contents: read` at the top of each workflow. Give a job more permissions only when the job needs them.
6. Never give production credentials to a job that runs code from a branch or a fork. Put deploy secrets in a protected environment that needs approval.
7. Do not use `pull_request_target` with a checkout of the pull request code.
8. Do not put `${{ github.event.* }}` values in a `run:` script. Put the value in `env:`, and use the environment variable.
9. Set `timeout-minutes` on each job.
10. Set `concurrency` so that a new push cancels the old run of the same branch. Do not cancel runs on the main branch.
11. Cache dependencies with a key from the lock file. Never cache secrets or build output that the next job trusts.
12. A skipped, cancelled, or empty check is not a pass.
13. Each workflow for pull requests runs the secret scan as a required check. A found secret fails the check. Nobody can accept it.

## Make a failed check stop the merge

1. Make each check a required status check in the branch protection rules, or in a ruleset.
2. Push a change with a failing test. Confirm that the merge is blocked.
3. When the platform cannot block the merge, write that in `AGENTS.md`.

## AI review of pull requests

Use AI review only when the owner selects it.

1. Tell the reviewer to find business logic errors, injection, edge cases, and N+1 queries, not style.
    Also tell it to mark each change to authentication, payments, or data deletion.
2. Make the AI review a required status check. A Blocking finding fails the check. Major and Minor findings are comments.
3. The AI review does not replace the `reviewer` agent or the owner's approval.

[references/ai-review.md](references/ai-review.md) has the tool choices, the workflow, and the merge rule.

## Workflow shape

```yaml
name: checks

on:
    pull_request:
    push:
        branches: [main]

permissions:
    contents: read

concurrency:
    group: ${{ github.workflow }}-${{ github.ref }}
    cancel-in-progress: ${{ github.ref != 'refs/heads/main' }}

jobs:
    test:
        runs-on: ubuntu-latest
        timeout-minutes: 15
        steps:
            - uses: actions/checkout@<40-character-sha> # v<version>
              with:
                  persist-credentials: false
            # Install from the lock file, then run the project's checks.
            - run: <install command from the dependencies skill>
            - run: <check commands from AGENTS.md>

    secrets:
        runs-on: ubuntu-latest
        timeout-minutes: 10
        steps:
            - uses: actions/checkout@<40-character-sha> # v<version>
              with:
                  persist-credentials: false
                  fetch-depth: 0
            # Install the pinned Gitleaks release, and check its SHA-256 from the release's checksums file.
            - env:
                  VERSION: <gitleaks version>
                  SHA256: <sha-256 of the linux_x64 archive>
              run: |
                  curl -sSfL -o gitleaks.tar.gz "https://github.com/gitleaks/gitleaks/releases/download/v${VERSION}/gitleaks_${VERSION}_linux_x64.tar.gz"
                  echo "${SHA256}  gitleaks.tar.gz" | sha256sum -c -
                  tar -xzf gitleaks.tar.gz gitleaks
            # Run the secret scan command of the team-workflow skill's references/ci.md, in RUNNER_TEMP.
            - env:
                  BASE_SHA: ${{ github.event.pull_request.base.sha || github.event.before }}
                  HEAD_SHA: ${{ github.event.pull_request.head.sha || github.sha }}
              run: |
                  if find . -path ./.git -prune -o \( -iname .gitleaksignore -o -iname .gitleaks.toml \) -print | grep -q .; then
                      echo "Remove .gitleaksignore and .gitleaks.toml." >&2; exit 1
                  fi
                  mkdir -p "${RUNNER_TEMP}/gitleaks-ignore"
                  printf '[extend]\nuseDefault = true\n' > "${RUNNER_TEMP}/gitleaks.toml"
                  ./gitleaks git --redact --ignore-gitleaks-allow --config "${RUNNER_TEMP}/gitleaks.toml" \
                      --gitleaks-ignore-path "${RUNNER_TEMP}/gitleaks-ignore" --log-opts="--text ${BASE_SHA}..${HEAD_SHA}" .
```

Replace each value in angle brackets. Get each action version and SHA with the `dependencies` skill.

## Run on changed files before you hand back

| Changed file | Command |
| --- | --- |
| A workflow file | `zizmor .github/workflows`, when zizmor is installed. `actionlint`, when actionlint is installed. |
| A workflow file | Push to a branch, and read the result of the run. A workflow that did not run is NOT RUN. |

Report PASS, FAIL, or NOT RUN with a reason.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Review a workflow file | [references/review.md](references/review.md) |
| Add an AI reviewer to pull requests | [references/ai-review.md](references/ai-review.md), with [assets/ai-review-instructions-template.md](assets/ai-review-instructions-template.md) |
| Read CI results | The `team-workflow` skill's `references/ci.md` |
