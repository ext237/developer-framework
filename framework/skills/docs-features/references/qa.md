# QA document (QA)

**Goal:** a person or an automated test proves that each requirement works, with steps that give the same result every time.

Copy [../assets/QA-template.md](../assets/QA-template.md) to start.

## Rules

1. Give each case an ID: `**JAMES-001-Q01**`. Put the ID at the start of the line.
2. Give each case a `**Covers:**` line with the requirement IDs it tests. Add the quality target IDs from `PROJECT.md`, such as `JAMES-N01`, when the case tests one.
3. State the preconditions: the user role, the test data, and the starting screen or state.
4. Write one action per step. Use the names that the user interface shows.
5. State the expected result with exact values, such as `Total: 42.00` or 2 rows. "Works" and "is recorded" are not results.
    When code and a test disagree, compare both with the task and the approved feature requirements. The requirements control the expected behavior. Report an unresolved requirement gap to the coordinator.
   Give the exact test data in the preconditions.
6. Test the normal path, the limits, and each failure path in the requirement. Bad input includes a missing value, the wrong type, and a value out of range. Examples of failure paths are a repeated request, two users who change one record, and a lost connection.
   Test only the failure paths that the project's actors and constraints allow. Skip a failure path that a non-goal excludes, such as two users on a one-user app.
   A choice from a list, or a new item when none fits, gets three cases. They are an empty list, a list of one wrong option, and a full list. This applies also when a language model makes the choice. Then run each case on several sample inputs, and give the expected count of correct choices.
7. Test the user-visible permission behavior with an allowed user and a denied user. Use the interface requirement ID in **Covers**. Confirm the enabled, absent, or disabled state that the requirement specifies. Check any required explanation with the keyboard and screen reader.
   Example: the allowed user sees an enabled Export button. The denied user does not see the Export button. The separate SEC case proves that the app refuses the protected action.
8. Include accessibility cases for each accessibility requirement on every supported platform. Test keyboard or equivalent non-pointer operation, screen reader names and navigation, focus, contrast, and text scaling. For web content, test zoom to 200%. For native apps, test the platform's accessibility settings and assistive technologies. Record the applicable criteria, test method, and expected result.
9. Mark each case **Automated** (give the test file and test name) or **Manual**.
10. Use synthetic test data only. Never use real customer data.

## Write the tests from the feature spec

1. Write the automated acceptance tests from the Approved feature spec, before the code or at the same time.
2. Write them from the requirements, not from the developer's code.
3. See each new test fail once, for the right reason: the behavior is missing or wrong. A test that never failed proves nothing.
4. To see the failure, use one of these:
    - Run the test before the change. This is the easiest way.
    - Run it during development, before the behavior is complete.
    - Break the behavior for one run, then restore it.
5. Record how you saw the failure, with the commit, in the **Results** table.
6. After the change, run the same tests without changes. Each must pass.

## Results

1. Record each run of each case as a new row in the **Results** table. Leave the table empty until the first run.
2. Put the run's files in a run folder in `.agents/runs/`. The `definition-of-done` skill's `references/test-records.md` gives the layout.
3. Use PASS, FAIL, BLOCKED, or NOT RUN.
4. When a case fails, record the result and the defect link. Do not change the expected result to make code pass. When the coordinator establishes that the test contradicts an approved requirement, correct the test and retain the prior result.
5. Keep the case steps unchanged when you record a result. Change steps only when the requirement changes.

## Manual-verification mode

Use this mode only for work that automated QA cannot test. Examples: a Thunderbird add-on, a Lightroom Classic plug-in, or other work inside a host application.

1. The owner approves the mode for each task, in writing. Record the approval and the date in the QA document. Without the approval, write automated tests.
2. Write manual cases in place of automated acceptance tests. Give each step one action and an exact expected result, as for each other case. Mark each case **Manual**.
3. The owner or another person does the steps, and records PASS or FAIL for each case in the **Results** table. An agent never records a result for a manual case.
4. The independent review, lint, and the skill checkers still apply.
5. Add a **Not automated** list to the QA document. List each part of the work that has no automated test, with the reason.
6. Write automated tests for each part that a tool can test, such as a function with no host application. The mode covers only the other parts.
