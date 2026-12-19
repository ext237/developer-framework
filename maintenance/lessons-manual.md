# Lessons from projects

This file is the procedure for the lessons that projects send to this repository. A lesson tells the maintainer about a problem in a framework file, with a proposed patch. Issue #51 records the design decisions.

The rules for projects are in `framework/skills/team-workflow/references/lessons.md`. Read them first. They give the stages, the causes, the key, and the fields of a lesson.

## Where lessons arrive

| Lesson | Place | Find it |
| --- | --- | --- |
| A lesson | An issue with a title that starts with `Lesson: ` | `gh issue list --state open --search "in:title Lesson:"` |
| A security lesson | A private vulnerability report with a summary that starts with `Lesson: ` | `gh api repos/ext237/developer-framework/security-advisories --jq '.[] \| select(.state == "triage") \| [.ghsa_id, .summary] \| @tsv'` |

A project agent sends a lesson without a person. A person in a project cannot set labels in this repository. Add the label `lesson` to each new lesson issue.

## Triage

Do these steps for each new lesson. Then list the lessons for the owner, with a recommendation for each.

1. **Duplicates:** search the open lessons for the same key. Compare the framework causes and fixes. When both agree, add any distinct evidence to the older issue. Link the older issue and close the newer one as a duplicate. Keep separate issues when the causes or fixes differ.
2. **Fields:** check the required fields in the project rules. Confirm that new or revised instructions follow ASD-STE100. When a required field is missing, recommend that the owner closes the lesson. The project agent does not read the comments.
3. **Still occurs:** compare the **Framework version** with `main`. Read the target section in `main`. When a later change fixed the problem, close the issue, and name the commit.
4. **Occurrences:** count independent failures in the issue and its comments. Count failures across files, runs, or projects. A lesson needs 2 occurrences unless the cause is **Wrong rule** or the finding is Blocking and in Security. When it has fewer, recommend that it waits for a second occurrence.
5. **Controls:** when the patch weakens a control, say so. The owner must approve it in writing.

The owner decides each lesson: work on it now, later, or close it with the reason.

## Make the change

1. Make a branch with the name `lesson-<issue number>`.
2. Apply the patch: `git apply`. When it does not apply, because the file changed after the framework version, make the same change by hand.
3. A different change is correct when it is better and of the same type. The cause sets the type. Example: for **Ignored rule**, a check is better than a second copy of a rule. Say why in the pull request. Apply ASD-STE100 to each instruction you add or revise.
4. Add the **Evaluation case** of the lesson to `evals/cases.json`. Put the target file in `covers`. When the case checks the result of the work, add a `result_check`. See "Evaluation runs" in `README.md`.
5. Do not read `evals/holdout.json`. The agent that writes a change never reads the held-out cases.
6. Do the checks in "Check a change" in `README.md`, and the token review in `token-review.md`.
7. Open the pull request. Write `Closes #<issue number>`. Do not name the project. The lesson does not name it.
8. A different session runs the held-out cases: `python3 -I maintenance/scripts/run_evals.py --holdout`. It reports only the result of each case to the pull request.
9. The owner merges.

## Security lessons

A security lesson stays private until the framework change is released.

1. Work in the draft advisory of the report. Use its temporary private fork for the change. Do not open a public issue or a public pull request.
2. Do the steps in "Make the change" in the private fork. Do not put the evaluation case in the public `cases.json` until the change is released.
3. After the release, the owner publishes the advisory, or closes the report with the reason.

## Held-out cases

`evals/holdout.json` has the same format as `evals/cases.json`. The agent that writes a change does not read it, so the change cannot fit these cases only.

1. In Claude Code, `.claude/settings.json` in this repository denies the read. Other runtimes have only this written rule.
2. When a lesson gives two good evaluation cases, put one in `holdout.json`. The owner chooses which.
3. Only the owner or a separate session adds a case to `holdout.json`.
