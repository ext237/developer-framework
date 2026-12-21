---
name: defects
description: Fixing defects at their root cause, not patching the symptom - reproduce, trace a wrong value back to where it first goes wrong, fix it there, and prove the fix with a test. Also defect records (the feature's DEFECTS file during development, GitHub issues or docs/defects/ after release), repeated failed fixes, and independent checks. Use when fixing a bug, a failing test, an error, or a crash, when reviewing a fix, or when a fix did not work.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Defects

**Goal:** fix the cause of a defect, where it starts. A change that only stops the symptom is not a fix. It hides the defect and adds technical debt.

## The rule

A check that skips code when a value is wrong is not a repair. The repair is to find out why the value is wrong.

```js
// Symptom patch: the total is wrong, and nobody knows why.
if (order.quantity != null) {
    unitPrice = order.total / order.quantity;
}
```

The question is not "how do I stop the division error?" The question is "why is `quantity` null?"
Trace it back. Possible causes: the import drops empty cells, a form skips a field, or a migration leaves old rows empty. Find the real one, and fix it there.

## Always apply

Write each defect record with the `asd-ste100` skill. Load it before you write.

1. Reproduce the defect first. A test must fail because of the defect before the code changes. The author of the `bugfix` task writes that test. The agent that fixes the code does not write it.
2. Trace the wrong value or state back to the first place where it differs from the expected value. That place is the cause. See [references/diagnosis.md](references/diagnosis.md).
3. Fix the code at the cause. Do not fix it where the symptom appears, unless the two are the same place.
4. A guard alone does not fix a failure. Guards: a null check, an empty `catch`, a default value, a retry, an early return.
5. A guard is correct only when the contract says that the value can be missing, such as an optional field. Then handle it as the requirement says. Do not skip the code silently.
6. Look for the same cause in other places: other callers, other imports, and other records with the same data.
7. Do not weaken a test, a validation, or a permission check to make a check pass.
8. A guess is not a cause. Write "suspected" until a test or other evidence confirms it.
9. When the cause is outside your scope, such as a vendor library or another team's service, stop. Tell the owner the cause and the evidence. See the temporary guard rules in [references/diagnosis.md](references/diagnosis.md).
10. After two fixes that did not work, stop. Record what you tried, and send the defect to the owner. The cause is often a gap in the requirements or the documents. The coordinator checks them first, and tells the owner which one looks wrong. A different agent or person makes the next attempt.
11. The person or agent that made the fix does not approve it. An independent reviewer checks the cause and the fix.

## Records

Record each defect, from each source. The agent that fixes a defect reads its record. Records are in one place, so a person can find them too.

| When the defect is found | Record |
| --- | --- |
| During development: by the reviewer, security, QA, performance, or the image report | One entry in the feature's `<feature ID>-DEFECTS.md` file. Use [assets/DEFECTS-template.md](assets/DEFECTS-template.md). |
| After release | A GitHub issue with the label `defect`, or a file in `docs/defects/`, as the project's `AGENTS.md` says. Use [assets/defect-template.md](assets/defect-template.md). |
| A security defect, at any time | The place on the **Security defects:** line of the project's `AGENTS.md`. Never a public issue. |

1. Keep the full history of a defect in its one entry: the finding, each attempt, each rejection, and each repair.
2. Before you write a record, search for an open record of the same defect. Update that record in place of a new one.
3. For GitHub issues: show the owner each draft, and create the issue after approval. Do not ask when `AGENTS.md` says that agents create issues without asking.
4. Rules for security defects, attempts, and closing: [references/records.md](references/records.md).

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Finding the cause: tracing, common symptom patches, temporary guards | [references/diagnosis.md](references/diagnosis.md) |
| Defect records, attempts, closing, reopening | [references/records.md](references/records.md) |
