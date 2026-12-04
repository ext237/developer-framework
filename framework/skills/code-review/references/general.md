# General review checks

**Goal:** check the parts of a change that every technology shares.

Apply each check that fits the change. Technology skills add their own checks in `references/review.md`.

## Requirements and scope

- The change does each requirement that it claims. Each requirement ID in the commit or the pull request is real.
- The change adds no feature, setting, or behavior that the REQ does not ask for.
- A change in behavior that the REQ does not describe is a Decision finding, not a Fix.

## Design

- Functions follow the `code-design` skill. Security-sensitive logic is in its own named function.
- Each name says what the code does. No new `utils`, `helpers`, or `common` file holds unrelated code.
- No logic is copied in two places. A shared rule has one home.
- Errors are handled or passed up. No error is caught and ignored without a comment that says why.
- Each name follows the `code-design` names rules. No public name changed without approval.
- The code says what happens for wrong, missing, denied, out-of-date, and repeated input. No failed operation reports success.
- Writes that must succeed together are in one transaction. An operation that can be sent twice is safe to repeat.
- The change adds no second system for permissions, logging, settings, scheduled jobs, or interface components.
- New files and folders follow the `code-design` files rules. No generated file was edited by hand. No unrelated file was moved, renamed, or reformatted.
- The formatter and the linter ran in check mode with the repository settings. No warning was turned off without a reason.
- Each class, module, and file has one job. A file that collected a second job is a finding, whatever its length.
- A fix changes the cause, not only the symptom. Use the `defects` skill.
- A fix adds a guard only when the contract allows the case. Guards: a null check, a default value, an empty `catch`, a retry, or an early return. Report each other guard as a symptom patch.

## Tests

- New behavior has a test. A fixed defect has a test that fails before the fix.
- Tests check results, not only that the code runs without an error.
- No test was deleted, skipped, or weakened to make the change pass. A changed expected result has approval from someone other than the author.
- No test passes only on a retry. A flaky test is a defect, not a pass.
- Tests use no fixed waits, and no shared data that another test changes.
- The test run used the reviewed commit.

## Comments and documents

- Comments follow the `asd-ste100` skill's `references/comments.md`. Line comments say why.
- Code follows the `code-design` skill's layout rules. Indents are 4 spaces. Each major block has a blank line and a short comment before it.
- No comment, `TODO`, or commented-out code is left without a reason.
- The README, the changelog, and the feature documents change when the behavior changes.

## Dependencies and files

- A new or upgraded package has approval. Use the `security-review` skill's `references/dependencies.md`.
- No secret, credential, personal data, or local path is in the change.
- No generated file, build output, or log file is in the change, unless the project requires it.

## Performance

- No query, file read, or remote call is inside a loop when one batch call can do the work.
- Lists and queries have a limit when the data can grow.

## Accessibility

Apply these checks when the change has a user interface:

- Each control works with a keyboard only and shows visible focus.
- Each control, image, and form field has a name that a screen reader can read.
- The page works at 200% zoom.
