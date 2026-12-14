# Defect records

**Goal:** the history of each defect is in one file, so the next person does not repeat a fix that already failed.

## When to write a record

- A defect found in released code.
- A defect found by QA, security, or a reviewer that the current change does not fix.
- A defect that an incident led to. Link the incident record.

A security finding with the status Rejected and its evidence is not a defect. A finding with the status Unconfirmed stays open. The `security-review` skill's `references/validation.md` gives the statuses.

When a review missed the defect, write the review in **Missed by**. The defect then needs a lesson. Use the `team-workflow` skill's `references/lessons.md`.

A defect found and fixed in the same change needs no record. Write the cause and the fix in the pull request.

## Tracker

The project's `AGENTS.md` names the defect tracker.

| Tracker | Record |
| --- | --- |
| Files | One file in `docs/defects/` for each defect, with the name below. |
| GitHub issues | One issue for each defect, with the label `defect`. The issue title starts with the record ID. Each attempt is a new comment. Close the issue with the rules below. |

Search before you write. Files: search `docs/defects/` for the symptom and the file names. GitHub: `gh issue list --label defect --search "<words>"`.
When `gh` is not installed or has no login, write the draft in the hand-back. Tell the owner that the issue is not created.

## Security defects

A public record tells attackers about a weakness before it is fixed.

1. Never put a security defect in a public issue, a public pull request, or a commit message.
2. Use a private place. Examples: a draft GitHub security advisory, a private issue tracker, or `docs/defects/` in a private repository.
3. In a public repository, put the record in `docs/defects/` only when Git does not track that folder.
4. When you are not sure that a place is private, ask the owner before you write the record.

## Names

Put each file record in `docs/defects/`. Name it with the project code, `DEF`, a 3-digit number, and a short description:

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
4. After two failed attempts, stop. Set the status to Escalated, and ask the owner.
5. The next attempt starts from the full record. Prefer a different agent or person.

## Status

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
