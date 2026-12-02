# QA document (QA)

**Goal:** a person or an automated test proves that each requirement works, with steps that give the same result every time.

Copy [../assets/QA-template.md](../assets/QA-template.md) to start.

## Rules

1. Give each case an ID: `**JAMES-001-Q01**`. Put the ID at the start of the line.
2. Give each case a `**Covers:**` line with the requirement IDs it tests.
3. State the preconditions: the user role, the test data, and the starting screen or state.
4. Write one action per step. Use the names that the user interface shows.
5. State the expected result as something a person or a test can see or measure.
6. Test the normal path, the limits, and each failure path in the requirement.
7. Test each permission with an allowed user and a denied user.
8. Include accessibility cases for each accessibility requirement: keyboard only, screen reader names, zoom to 200%.
9. Mark each case **Automated** (give the test file and test name) or **Manual**.
10. Use synthetic test data only. Never use real customer data.

## Results

1. Record each test run in the **Results** table: case, date, commit, result, and evidence link.
2. Use one result per row: PASS, FAIL, BLOCKED, or NOT RUN.
3. When a case fails, keep the expected result unchanged. Record the defect link.
4. Keep the case steps unchanged when you record a result. Change steps only when the requirement changes.
