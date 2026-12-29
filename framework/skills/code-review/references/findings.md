# Review findings and report

**Goal:** the author knows what to fix, where, and how urgent it is. Each decision that the author must make is a short choice.

The `security-review` skill uses this format too.

## Finding types

| Type | Use when | What you give |
| --- | --- | --- |
| **Fix** | The defect is clear, and one correct fix exists. | The file, the line, the rule, and the fix. |
| **Decision** | Two or more correct fixes exist, or the requirement is unclear. | A question with options A, B, and C, plus "None of these". |

1. Write each option of a Decision as a different result, not a different wording of one result.
2. Put the option you recommend first. Say why in one sentence.
3. When the author picks "None of these", ask the author to state the intent.

## Severity

| Severity | Use when |
| --- | --- |
| **Blocking** | Wrong behavior, a security weakness, data loss, a failing test, or a missed requirement. Do not merge. |
| **Major** | A broken project rule that makes the code hard to change or test, such as a missing test for new behavior. Fix before merge. |
| **Minor** | Style or naming. The behavior is correct. Fix now or later. |
| **Advisory** | An improvement that is not a defect, such as a faster version that a benchmark proves. The owner decides. It does not stop the merge. |

## Lesson

For each Blocking and Major finding, suggest the stage and the cause of the lesson, such as `Build / Ignored rule`. The `team-workflow` skill's `references/lessons.md` gives each value. Read the instructions that the author had: the feature spec, the task file, and the skills. The agent that fixes the finding confirms the lesson.

## Result

Give one result for the review:

| Result | When |
| --- | --- |
| **Approved** | No findings, or only Minor and Advisory findings. |
| **Changes required** | One or more Blocking or Major findings. |
| **Not reviewed** | A required check did not run, or the diff or the evidence is missing. Say what is missing. |

Do not give Approved when a required check did not run.

## Report

Use this structure. Number the findings, so the author can reply with "F2: fixed, D1: B".

```markdown
# Code review: <branch, pull request, or change name>

**Result:** Changes required
**Reviewed:** <commit hash>, <number> files
**Requirements:** <feature ID, or "No feature spec">
**Skills applied:** <such as wordpress, php, code-design>

## Checks run

| Check | Command | Exit |
| --- | --- | --- |
| Tests | `composer test` | 0 |

## Findings

**F1 (Blocking, Correctness)** `src/Export.php:42`: rule `php` security, input 3.
The `limit` value goes to the query without a range check.
**Fix:** Validate `limit` as an integer from 1 to 500. Reject other values.
**Lesson:** Build / Ignored rule (suggested).

**D1 (Major, Correctness)** `src/Export.php:88`: JAMES-001-R04 omits the empty-export result.
**Lesson:** Specification / Missing rule (suggested).
**A.** Return a header-only file. (Recommended: the importer needs the header.)
**B.** Return HTTP 204 with no file.
**C.** Show "No records to export."
**D.** None of these.

## Summary

Blocking: 1. Major: 1. Minor: 0. Advisory: 0.

## External or unvalidated findings

The coordinator uses this triage only for findings from an outside LLM, automated review tool, previous review, or a reviewer whose claim conflicts with an approved design. A normal reviewer validates its own findings against the diff and requirements. Security findings continue through the security-validator process.

Classify each externally supplied or disputed finding:

- **Real:** the code violates a requirement, approved design, security rule, test expectation, or applicable technical rule. Record the evidence, create the fix, and verify it against the original finding.
- **Not real:** the claimed problem is already handled by the code or evidence. Do not change code. Record the checked path and evidence.
- **By design:** the behavior is intentional and supported by an approved requirement, design decision, project pattern, or owner decision. Do not change code merely to satisfy the finding. Record the supporting decision.
- **Unconfirmed:** the available evidence cannot prove or disprove the claim. Do not make a speculative change. Record what was checked and escalate or keep it open when the risk warrants it.

Use **Disposition** for this classification and **Status** separately for lifecycle, such as Open, Fixed, Accepted, or Task. Preserve Not real and By design findings in the review record.

## For other reviewers

None.
```

Count the findings from the final list, after you remove duplicates.
Give the area of each finding: Correctness, Security, Performance, Tests, or Documents.
Report only the findings in your own area. The `team-workflow` skill's "Review stage" gives the owner of each area.
For a problem in a different area, write one line under "For other reviewers".
