# General review checks

**Goal:** check the parts of a change that every technology shares.

Apply each check that fits the change. Technology skills add their own checks in `references/review.md`.

## Checks that a script does

`scripts/check_diff.py` finds the mechanical problems in the added lines. [diff-checks.md](diff-checks.md) lists each check.
The formatter and the linter find the layout problems, such as the indent size.
Report the results of these tools. Do not look for the same problems by hand.

## Requirements and scope

- The change does each requirement that it claims. Each requirement ID in the commit or the pull request is real.
- The change adds no feature, setting, or behavior that the feature spec does not ask for.
- A change in behavior that the feature spec does not describe is a Decision finding, not a Fix.

## Design

- Functions follow the `code-design` skill. Security-sensitive logic is in its own named function.
- Each name says what the code does. No file collects unrelated code, also when its name is not a catch-all name.
- No logic is copied in two places. A shared rule has one home.
- Errors are handled or passed up. The script finds an empty `catch`. Look for other ways to hide an error: a default return value, a log line only, or a success response.
- Each name follows the `code-design` names rules. No public name changed without approval.
- The code says what happens for wrong, missing, denied, out-of-date, and repeated input. No failed operation reports success.
- Writes that must succeed together are in one transaction. An operation that can be sent twice is safe to repeat.
- The change adds no second system for permissions, logging, settings, scheduled jobs, notifications, or interface components.
- When the project has `docs/project/patterns.md`: each control, position, size, and word agrees with its row in **Design choices**. A second control type for the same type of input is a finding. A difference from a framework default is not a finding.
- When the project has `docs/project/patterns.md`: each feedback, notification, and repeated interaction uses the call of its entry. A new behavior has a Found, Provisional, or Conflict entry in the same change. The `docs-project` skill has the rules.
- New files and folders follow the `code-design` files rules. No generated file was edited by hand. No unrelated file was moved, renamed, or reformatted.
- The formatter and the linter ran in check mode with the repository settings. Each suppression reason that the script accepted is a true reason.
- Each class, module, and file has one job. A file that collected a second job is a finding, whatever its length.
- A fix changes the cause, not only the symptom. Use the `defects` skill.
- A fix adds a guard only when the contract allows the case. Guards: a null check, a default value, an empty `catch`, a retry, or an early return. Report each other guard as a symptom patch.
- A required field stays required in parsing and validation code. A required field that the code makes optional, with a default, hides a missing value. Report it, also when each test passes.
- A `catch` covers only the call that it guards. A check that throws its own error, such as "newer version", is outside that block. A `catch` that changes a specific error into a general one, such as "unreadable", is a finding.
- Code that deletes or remakes data to recover from an error names each error that leads there. Each error must prove that the data is lost. A busy, locked, or permission error does not. A test holds the store open with a second connection.

## Tests

- New behavior has a test. A fixed defect has a test that fails before the fix.
- Tests check results, not only that the code runs without an error.
- Tests send bad values to each new or changed input that comes from outside the code. Inputs: a form field, a command-line argument, an API request, a file, or a public function. Bad values: a missing value, `null`, the wrong type, and a value out of range. Skip a value that the type system rejects before the code runs.
- Tests use the exact limits and the values next to them. Example: for an integer from 1 to 5, send no value, `null`, `"abc"`, 2.5, 0, 1, 5, and 6.
- Tests make each condition in the change true at least one time and false at least one time. For `a and b`, do this for `a` and for `b`.
- For a positive or negative value, or a direction, tests check both sides and zero. Example: time zones east of UTC, west of UTC, and UTC.
- Do not accept high line coverage as proof that the tests are sufficient. Check the test rules above.
- No test was weakened to make the change pass, such as with a looser assertion. A changed expected result has approval from someone other than the author.
- No test passes only on a retry. A flaky test is a defect, not a pass.
- Tests use no shared data that another test changes.
- The test run used the reviewed commit.

## Comments and documents

- Comments follow the `asd-ste100` skill's `references/comments.md`. Line comments say why.
- Code follows the `code-design` skill's layout rules. Each major block has a blank line and a short comment before it.
- No commented-out code is left without a reason.
- The README, the changelog, and the feature documents change when the behavior changes.

## Dependencies and files

- A new or upgraded package has approval. Use the `dependencies` skill's `references/review.md`.
- No secret, credential, or personal data is in the change. The `security-review` skill's secret scanner also looks.

## Performance

- No query, file read, or remote call is inside a loop when one batch call can do the work.
- Lists and queries have a limit when the data can grow.

## Accessibility

Apply these checks when the change has a user interface:

- Each control works with a keyboard only and shows visible focus.
- Each control, image, and form field has a name that a screen reader can read.
- The page works at 200% zoom.
