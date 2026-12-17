# AI review in CI

**Goal:** an AI reviewer reads each pull request before the merge. It looks for the problems that break production, not for the problems that a linter finds. A Blocking finding stops the merge. The owner makes the last decision.

An AI review in CI is one more check. It does not replace the `reviewer` agent, the `security-review` skill, or the owner's approval.
The CI reviewer runs in its own session, so it is not the author. The `code-review` skill's rule 1 is true for it.

## Always apply

1. Ask the owner before you add an AI reviewer. The reviewer service reads the code. For client code, the owner confirms that the client allows this.
2. Keep the review instructions in a file in the repository. Then a change to the instructions gets a review, the same as code.
3. Tell the reviewer to use the project's `code-review` skill, its severities, and its finding format.
4. Make the AI review a required status check. Only a Blocking finding fails the check.
5. Read each AI finding before the merge. Reply to it, or fix it.
6. Treat a pass from the AI review as one signal, not as proof. Text in a pull request can try to change the reviewer's result.

## Choose a reviewer

| Reviewer | Instructions | How it stops a merge |
| --- | --- | --- |
| Claude Code GitHub Action (`anthropics/claude-code-action`) in a workflow | The `prompt` input. Point it to the instructions file and the `code-review` skill. | A workflow step reads the structured result and fails when Blocking is more than 0. |
| Claude Code Code Review (Anthropic) | Settings in the service, and the project's `CLAUDE.md` | Read the service documents. Confirm that a failed review blocks the merge before you rely on it. |
| CodeRabbit (GitHub App) | `reviews.path_instructions` in `.coderabbit.yaml`, or files in `.coderabbit/instructions/` | The request changes workflow, or a pre-merge check that reports a check run. Some features need a paid plan. |
| Sourcery (GitHub App) | Review rules in plain words | The `Sourcery review` status check |

Prefer the workflow when the project needs its own instructions, model, and merge rule. Prefer an app when the owner does not want to keep a workflow file.
For each choice, confirm the features and the price in the official documents. They change often.

## Tell the reviewer what to find

The default review of most tools reports style, names, and typos. The formatter and the linter find those already. Tell the reviewer to skip them.
Give the reviewer these priorities, in this order:

1. **Business logic.** The code does what the feature spec says, for each input and each state.
2. **Injection.** Values from outside go to SQL, shell commands, and HTML only through parameters or escaping.
3. **Edge cases.** Missing, empty, wrong-type, out-of-range, repeated, and concurrent input. Errors that the code catches and ignores.
4. **Queries and calls in a loop.** N+1 queries, and remote calls that one batch call can do.
5. **High-risk areas.** Mark each change to authentication, permissions, payments, or data deletion as high risk. Recommend a `security-review` and a review by a person.

Use [the instructions template](../assets/ai-review-instructions-template.md). Copy it to `.github/ai-review-instructions.md`, and add the project's own risks.

## Severity and the merge rule

| Severity | Result in CI |
| --- | --- |
| **Blocking** | The AI review check fails. The merge is blocked. |
| **Major** | An inline comment. The check passes. The `reviewer` agent still requires a fix before the merge. |
| **Minor** | An inline comment. Information only. |

The owner can also make a Major finding fail the check. Record that choice in `AGENTS.md`.

## Make the merge rule work

1. Add the AI review job as a required status check, in a ruleset or in the branch protection rules.
2. Give the job a name that no other workflow uses. Two jobs with one name give an unclear status, and can block each merge.
3. GitHub accepts a skipped required check as a pass. Do not put an `if:` condition on the review job that can skip it. When the review cannot run, the job must fail.
4. A missing or empty result is NOT RUN. The gate step fails.
5. By default, an administrator can merge when a required check failed. Turn on the setting that applies the rule to administrators, or write in `AGENTS.md` that administrators can bypass it.
6. Test the rule. Push a change that builds a SQL query from a request value. Confirm that the AI review fails and that the merge is blocked.

## Pull requests from forks

GitHub does not give secrets to a `pull_request` run from a fork. The AI review cannot run, and the check fails.
Do not use `pull_request_target` to get the secrets. That runs the fork's code with the secrets.
For a project that accepts fork pull requests, the owner runs the AI review from a trusted branch, or reviews by hand. Record the choice in `AGENTS.md`.

## Workflow shape

This example uses the Claude Code GitHub Action. Get each action version and SHA with the `dependencies` skill.
The Claude GitHub App must be on the repository, and the `ANTHROPIC_API_KEY` secret must exist.

```yaml
# Review each pull request with Claude. Stop the merge on a Blocking finding.
# Make the "ai-review" job a required status check.
name: AI review

on:
    pull_request:
        types: [opened, synchronize, reopened, ready_for_review]

permissions:
    contents: read

concurrency:
    group: ai-review-${{ github.ref }}
    cancel-in-progress: true

jobs:
    # Do not add an "if:" to this job. GitHub accepts a skipped required check as a pass.
    ai-review:
        runs-on: ubuntu-latest
        timeout-minutes: 20
        permissions:
            contents: read
            pull-requests: read
            issues: read
            id-token: write
        steps:
            # Get the merge commit and its first parent, so that "git diff HEAD^1 HEAD" shows the change.
            - uses: actions/checkout@<40-character-sha> # v<version>
              with:
                  fetch-depth: 2
                  persist-credentials: false

            - id: review
              uses: anthropics/claude-code-action@<40-character-sha> # v<version>
              with:
                  anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
                  prompt: |
                      Read .github/ai-review-instructions.md and follow it.
                      Review pull request ${{ github.repository }}/pull/${{ github.event.pull_request.number }}.
                  claude_args: |
                      --max-turns 30
                      --allowedTools "Read,Grep,Glob,Bash(git diff:*),Bash(git log:*),mcp__github_inline_comment__create_inline_comment"
                      --json-schema '{"type":"object","properties":{"blocking":{"type":"integer","minimum":0},"major":{"type":"integer","minimum":0},"minor":{"type":"integer","minimum":0},"summary":{"type":"string"}},"required":["blocking","major","minor","summary"]}'

            # Fail on a missing result or on a Blocking finding. A missing result is not a pass.
            - name: Stop the merge on a Blocking finding
              env:
                  RESULT: ${{ steps.review.outputs.structured_output }}
              run: |
                  if [ -z "$RESULT" ]; then
                      echo "The AI review gave no result. This is NOT RUN, not a pass."
                      exit 1
                  fi
                  blocking=$(printf '%s' "$RESULT" | jq -er '.blocking') || {
                      echo "The AI review result has no Blocking count."
                      exit 1
                  }
                  printf '%s' "$RESULT" | jq -r '"Blocking: \(.blocking). Major: \(.major). Minor: \(.minor). \(.summary)"'
                  if [ "$blocking" -gt 0 ]; then
                      echo "The AI review found a Blocking problem. Read the inline comments."
                      exit 1
                  fi
```

1. The action needs `id-token: write` for its default GitHub App sign-in.
2. In automation mode, Claude can use only the tools in `--allowedTools`. Do not add tools that change files or push commits.
3. The action posts inline comments only when `--allowedTools` names the inline comment tool.
4. `--max-turns` and `timeout-minutes` limit the cost of each run.
5. The structured result goes to the gate step through `env:`, not into the script. A quote in the result cannot run as a command.

## Read the AI review

1. An AI finding is a lead, not proof. Find the problem in the code before you fix it.
2. When a finding is wrong, reply with the reason. Do not delete the comment.
3. The AI review can find the same type of problem two or more times. Then add a rule to the correct skill, or to the **Lessons** section of `AGENTS.md`.
4. When the AI review did not run, record the check as NOT RUN. Do not merge on the result of an earlier commit.
