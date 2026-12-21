# Token review

This file is the procedure to find excess text in a change to the framework. It also holds the open items of the current review.

Read this file, then `AGENTS.md`. Then do the steps.

## When to do a token review

Do a token review only when the owner asks, and before a release. Do not do one for each pull request. Issue #64 records the reason.

Review each file that the diff changes, and read the full file. Do not review files that the diff does not change. Each earlier review accepted those files.

## Goal

Agents in other projects read less text, and do the same work. The owner's plan has a limit on tokens for each 5 hours and each week.

Remove text that burns tokens or makes agents wander. Keep each instruction that agents need.

## Keep rules

1. Keep every control: security, permission, approval, accessibility, and required-check rules. Keep them also when another file repeats them.
2. Keep a rule against a mistake that agents really make. Cut a rule against something that an agent would never do.
3. Keep an example when it shows something that a sentence cannot: a format, a signature, or a calculation. Make it as long as clarity needs, and no longer.
4. Keep the format of each report that the owner approves from.
5. Keep facts that agents use: versions, limits, and names.
6. Cut a repeat only when both copies load together. Then link to the one copy.

## Decisions

The owner made these decisions. Apply them. Do not ask the owner again.

1. Skip the `defects` and `docs-incidents` skills. They load rarely.
2. An asset file that lands in a project has no text for the agent. The agent uses the full asset file as an example. Each instruction for the agent goes in the skill's `.md` files.
3. Keep the SPDX lines at the top of each asset file and script.
4. A skill `description` or a file in `framework/agents/` changes only with the owner's approval. The change needs `run_evals.py --changed`, which uses model calls.
5. Do not merge skills, and do not move rules between skills, in a token review.

## What loads, and when

| Text | When an agent reads it |
| --- | --- |
| `setup/templates/AGENTS-template.md` | Each session |
| Each skill `description` | Each session, for each installed skill |
| `framework/agents/*/AGENT.md`, and the full `SKILL.md` of each skill in its `skills:` list | Each start of that role agent |
| Other `SKILL.md` files | Each time the skill loads |
| `references/` and `assets/` | Only when a rule sends the agent there |

A cut in the first three rows saves the most tokens.

## Steps

1. List the changed files:

    ```sh
    git diff --name-only main...HEAD -- framework setup/templates
    ```

2. Measure the change. The script compares the framework to `maintenance/token-baseline.tsv`. It uses no model calls.

    ```sh
    python3 -I maintenance/scripts/token_review.py compare
    ```

3. Get a review from a separate agent. Never review the work of your own session. Use the `t0` runner from `models.json`, with the brief in "Review brief" below. Run it in a working folder that holds the branch, and follow "Merge code reviews" in `maintenance/README.md`. The model makes its own diff. Stop the run after 20 minutes:

    ```sh
    perl -e 'alarm shift; exec @ARGV' 1200 codex exec -s read-only -m <t0 model from models.json> -c model_reasoning_effort="<t0 codex_effort from models.json>" --ephemeral -C . -o review.md "Read the Review brief in maintenance/token-review.md and follow it. The branch is <branch>. The base is main." < /dev/null
    ```

    Run `git status --porcelain` in the working folder after the review. The output must be empty. When codex does not answer, report the review as NOT RUN.

4. Check each finding against the file. Remove each finding that is false, or that a decision above closes.
5. Write each finding that remains in "Open items" below. Use the format in "Finding format".
6. Give the findings to the owner one at a time. Give the options and your recommendation. Approval is words such as "I agree" or "let's do that". "Ok" is not approval.
7. Apply each decision. Run the checks for the changed files, from "Check a change" in `maintenance/README.md`.
8. When the owner makes a decision that applies to all reviews, add it to "Decisions" above.

## Before the merge

1. For each open item that the owner did not decide, make a GitHub issue with the `token-optimization` label. Put the finding and the options in the issue. Make an issue only for the items that the owner tells you to defer. When the label does not exist, make it with `gh label create token-optimization`.
2. Write "None." under "Open items". CI fails each pull request while this section has items.
3. Write the new baseline, and commit it with the change:

    ```sh
    python3 -I maintenance/scripts/token_review.py measure --write maintenance/token-baseline.tsv
    ```

## Finding format

```markdown
1. **<file>:<line>: <short name>**
   Found: <the text, and why it costs tokens or makes agents wander>
   Options: A. <recommended> B. <other> C. Keep.
   Recommendation: A, because <reason>.
```

## Review brief

You review the files that a pull request changes. You did not write the change.

1. Run `git diff --name-only main...HEAD -- framework setup/templates`. Read each file in full.
2. Find text that burns tokens or makes agents wander. Examples:
    - a repeat in a file that loads together with the copy;
    - a rule against something that agents never do;
    - an example that a sentence can replace.
3. Also find text that the change cut, and that a Keep rule protects. Use `git diff main...HEAD`.
4. Apply the Keep rules and the Decisions in `maintenance/token-review.md`. Do not report an item that a decision closes.
5. Do not change files. Do not run Git commands that change the repository.
6. Report only findings, in the finding format. Put the largest token cost first. When you find nothing, write "No findings".

## Open items

None.
