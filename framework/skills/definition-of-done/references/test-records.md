# Test records

**Goal:** each test result shows what was tested, against which requirements, with which tests, on which commit. Another person can repeat the test from the record.

## Test run folders

Each test run gets one folder:

```text
.agents/runs/
    2026-12-03-JAMES-001-qa/
        report.md                   The test report. Use assets/test-report-template.md.
        playwright-results.json     The test runner's own output, such as JSON or JUnit XML.
        screenshots/                Evidence for failed tests.
        coverage.md                 The code that no test reached. See coverage-runs.md.
```

1. Name the folder with the date, the feature ID, and the role: `qa`, `security`, or `review`. Add `-2` for a second run on the same day.
2. Copy the runner's report files into the folder. Do not write a second format by hand.
3. Remove passwords, tokens, and personal data from all evidence.
4. `.agents/runs/` is not in Git. Setup adds it to `.gitignore`.

## What the report links to

The report links to each source by its path and the commit, so Git can show the exact file that was used:

- The requirements document: `docs/milestones/milestone-1/JAMES-001-tenant-export/JAMES-001-FEATURE.md`
- The QA instructions: `JAMES-001-QA.md`, and the SEC instructions: `JAMES-001-SEC.md`
- Each test script that ran: `tests/e2e/JAMES-001-export.spec.ts`
- The settings and data that the tests used, such as a fixture file

When a source is not in Git, copy it into the run folder. A link to a file that can change is not evidence.

## Results

Give each case one result:

| Result | Meaning |
| --- | --- |
| PASS | The case ran, and the actual result matched the expected result. |
| FAIL | The case ran, and the actual result did not match. Link the defect. |
| BLOCKED | The case did not run because a tool, an account, or a service was missing. Say what. |
| NOT RUN | The case was not run yet. |

Never change the expected result in the QA or SEC document to match a failure. The `defects` skill covers the fix.
Record a Python test timeout as FAIL. Give the file, limit, duration, output, and cleanup result. State when cleanup could not be verified. Do not record a timed-out test as PASS.

## Hand-off between agents

1. The QA or security agent writes the run folder. Its last message gives the path of `report.md` and one line: "Passed", or "Failed: 3 findings".
2. The orchestrator reads the report. When it gets no message, it reads the newest run folder for the feature.
3. The orchestrator gives the developer agent the report path and the defect record paths. It does not copy the findings into its message.
4. Findings use the `code-review` skill's findings format, so review and test findings have one form.

## The Results tables

Each run of each case adds one row to the Results table of the feature's QA or SEC document. The rows serve two reviews: performance and rework.

1. Add the row when the run ends: case, date, commit, result, duration, run folder, and defect.
2. Add rows at the end. Do not change or delete a row, except in the cleanup below.
3. Write the case duration from the test runner's report, in seconds.

After the merge, write a summary in the pull request: the commit, the number of cases for each result, and the defect IDs.

## Performance review

Compare the durations of each case over time. A case that becomes slower can show a performance problem in the product.

1. Compare runs in the same environment only.
2. When a case takes 50% longer than its average of the last 5 passing runs, report it to the owner. The project can set a different limit.
3. The `web-testing` skill's `references/performance.md` covers page speed measurements. Duration is a first warning, not a measurement.

## Rework review

Rework is work that was done again: failed runs, fixes that did not work, and rejected findings. The review finds the causes, so that the skills or the training can improve.

The owner sets how often the review runs, such as monthly. For each feature in the period:

1. Count the FAIL rows, and the cases that failed more than once.
2. Count the defects with more than one attempt. The `defects` skill records the attempts.
3. Count the review findings that the author rejected, and the fixes that the reviewer rejected.
4. Group the causes: an unclear requirement, a missing or wrong skill rule, a wrong test, or a tool problem.
5. For each group, recommend a change: a requirement template, a skill rule, a test, or training. The owner decides.

## Cleanup

The owner starts each cleanup by hand. No agent cleans on a schedule or a date. Clean only rows that a rework review covered:

1. Keep the last PASS row of each case for each release. Keep these rows for the life of the project.
2. Delete the other rows only after the rework review that covers them.
3. Delete the run folders that no row links to, unless the project keeps test evidence. Setup asks the owner.

## Release test report

Write `docs/releases/<version>-test-report.md` before each release, from the final run of each feature in the release.

1. List each feature, its requirement IDs, and the final result of each case.
2. Give the release commit, and the date of each final run.
3. List each defect that the release fixes, and each open defect that the release accepts. Name who accepted it.
4. A person approves the report before the release.

## Keeping test evidence

Most projects keep only release test reports and defect records.
When a client or a contract requires more, setup records the rule. Then keep the run folders of each release in the place that the owner chose.
