# GitHub Actions

**Goal:** each workflow runs only the action code that the owner approved, with the smallest permissions.

A tag such as `v4` can move to new code. A full commit SHA cannot move.

## Pin each action

1. Pin each `uses:` line to a full 40-character commit SHA. Put the version in a comment:

    ```yaml
    - uses: actions/checkout@<40-character-sha> # v<version>
    ```

2. Find the latest stable release of the action, with the 7-day wait: `gh api repos/<owner>/<repo>/releases/latest --jq '{tag_name, published_at}'`.
3. Get the commit SHA of that release tag from the action's own repository:

    ```sh
    gh api repos/<owner>/<repo>/commits/<tag> --jq .sha
    ```

4. Compare the SHA with the commit on the release page. A SHA from a fork is not the official code.
5. Pin reusable workflows the same way. Pin a `docker://` image by digest.
6. Write the dependency report for each new action. Use [report.md](report.md).

## Choose actions

1. Prefer actions from GitHub (`actions/*`) and from the tool's own publisher.
2. For a small action from another publisher, read its code. Or write the steps in the workflow.
3. Do not use an action that is archived or that has no release in the last 24 months.

## Workflow security

1. Set `permissions: contents: read` at the top of the workflow. Give a job more permissions only when the job needs them.
2. Set `persist-credentials: false` on `actions/checkout`, unless a later step pushes.
3. Do not use `pull_request_target` with a checkout of the pull request code.
4. Do not put `${{ github.event.* }}` values in a `run:` script. Put the value in `env:`, and use the environment variable.
5. Never give production credentials to a job that runs code from a branch.
6. Ask the owner before you add or change a workflow file.

## Keep actions current

Use Dependabot to update the SHA pins, with a 7-day wait:

```yaml
version: 2
updates:
    - package-ecosystem: github-actions
      directory: /
      schedule:
          interval: weekly
      cooldown:
          default-days: 7
```

## Check

When zizmor is installed, run it on the workflow files: `zizmor .github/workflows`.
zizmor finds actions with no SHA pin, too many permissions, and unsafe values in `run:` scripts.
