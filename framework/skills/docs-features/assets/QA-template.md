# PROJ-000-QA: Feature name

[One sentence: the acceptance tests that show that the feature works, for the QA agent and the owner.]

**Status:** Draft
**Approved by:** Not approved.

Replace `PROJ-000` with the feature ID, and `Feature name` with the feature's name. Save the copy as `PROJ-000-QA.md` in the feature folder. Delete this line.

## Test data and setup

- Test users and their roles.
- Synthetic test data.
- Environment, such as the local site or the staging site.

## Cases

**PROJ-000-Q01** Short name of the case.

**Covers:** PROJ-000-R01, PROJ-N01
**Type:** Manual, or Automated (`tests/path/file`, `test name`)
**Preconditions:** The user role, the data, and the start screen.

1. Do the first action.
2. Do the next action.

**Expected:** The result that a person or a test can see or measure.

**PROJ-000-Q02** The Export button follows the user's permission.

**Covers:** PROJ-000-R03
**Type:** Automated (`tests/path/file`, `test_export_button`)
**Preconditions:** Use one test account with export permission and one without it.

1. Open the export screen with the allowed account.
2. Open the same screen with the denied account.

**Expected:** The allowed account sees an enabled Export button. The denied account does not see the button.

## Results

Leave the table empty until the first run. Add one row for each run of each case. The `definition-of-done` skill explains the cleanup and the reviews.

| Case | Date | Commit | Result | Duration | Run | Defect |
| --- | --- | --- | --- | --- | --- | --- |
