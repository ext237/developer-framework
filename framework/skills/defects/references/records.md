# Defect records

**Goal:** the history of each defect is in one file, so the next person does not repeat a fix that already failed.

## When to write a record

Write a record for each defect:

- A defect found during development by the reviewer, security, QA, performance, or the image report. Write it also when the same change fixes it.
- A defect found in released code.
- A defect that an incident led to. Link the incident record.

A security finding with the status Rejected and its evidence is not a defect. A finding with the status Unconfirmed stays open. The `security-review` skill's `references/validation.md` gives the statuses.
An Advisory finding is not a defect. The coordinator shows it to the owner, as the `team-workflow` skill says.

When a review missed the defect, write the review in **Missed by**. The defect then needs a lesson. Use the `team-workflow` skill's `references/lessons.md`.

## Where the record goes

| When | Record |
| --- | --- |
| During development | One entry in `docs/milestones/milestone-<number>/<feature folder>/<feature ID>-DEFECTS.md`. Git tracks this file. IDs: the feature ID, `D`, and a 2-digit number: `JAMES-004-D01`. |
| After release, `AGENTS.md` says GitHub issues | One issue for each defect, with the label `defect`. The issue title starts with the record ID. Each attempt is a new comment. |
| After release, `AGENTS.md` says files | One file in `docs/defects/` for each defect, with the name below. |

Search before you write. DEFECTS file: read it. GitHub: `gh issue list --label defect --search "<words>"`. Files: search `docs/defects/` for the symptom and the file names.
When `gh` is not installed or has no login, write the draft in the hand-back. Tell the owner that the issue is not created.

## Security defects

A public record tells attackers about a weakness before it is fixed.

1. Never put a security defect in a public issue, a public pull request, or a commit message. Never put it in a file that Git tracks.
2. The **Security defects:** line of the project's `AGENTS.md` gives the place. When the line says `Not checked yet`, do the check below first.
3. **The check, one time, when the first feature folder is created.** Find out if the repository can have a private GitHub security advisory. It can when the repository is on GitHub and is public. For example: `gh api repos/<owner>/<repo> --jq .visibility`.
    - When it can: write `Security defects: draft GitHub security advisory.` on the line.
    - When it cannot: write `Security defects: <feature folder>/security-defects/ (Git-ignored)` on the line. Add `security-defects/` to `.gitignore`. Tell the owner.
4. Do not edit an installed skill to record this choice. The skills read the `AGENTS.md` line.
5. In both cases, write a one-line pointer in the feature's DEFECTS file: the defect ID and where the details are. Put no details in the pointer.
6. In a `security-defects/` folder, write one file for each defect, with the same fields as a DEFECTS entry. Name it with the defect ID: `JAMES-004-D03.md`. Its ID uses the same number list as the feature's DEFECTS file.
7. When a repository becomes public, check again before it is made public. Move each open security defect out of each tracked file first.

## Names

For a bug report after release in files, put each record in `docs/defects/`. Name it with the project code, `DEF`, a 3-digit number, and a short description:

```text
docs/defects/JAMES-DEF-007-import-drops-quantity.md
```

1. The project code is the one in `docs/README.md`.
2. Never reuse a number. Use the same ID in the issue title, the pull request, the commits, and the tests.
3. Link each requirement ID and feature ID that the defect affects.

## Attempts

1. Give each fix that you submit an attempt number: Attempt 1, Attempt 2.
2. For each attempt, record the cause that you found, the fix, the commit, the test, and the result.
3. Add new entries at the end. Do not change or delete an earlier entry. Add a note to correct it.
4. After two failed attempts, stop. Set the status to Escalated, and send the defect to the owner. Before that, the coordinator checks the requirement and the documents, and writes which one looks wrong.
5. The next attempt starts from the full record. Prefer a different agent or person.

## Status

In a DEFECTS file, write the status on the entry's **State:** line.

| Status | Meaning |
| --- | --- |
| Open | Reported. Nobody works on it yet. |
| Investigating | Someone looks for the cause. |
| In review | A fix is submitted. An independent reviewer and QA check it. |
| Escalated | Two attempts failed. The owner decides the next step. |
| Closed | The reviewer accepted the cause and the fix, and the tests pass. |

## Close and reopen

1. The person or agent that made the fix does not close the record.
2. Close it only when the reviewer accepts the cause and the fix, and the test that showed the defect passes.
3. When the defect affects a security control, the `security-review` skill checks the fix before you close it.
4. When the defect comes back, reopen the same record. Do not start a new one.
5. When a new defect has the same symptom but a different cause, write a new record. Link the old one.
