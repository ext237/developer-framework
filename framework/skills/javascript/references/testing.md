# Testing

**Goal:** each function that makes a decision has a test that proves it, and each test gives the same result on each run.

## Choose the runner

| Project | Runner | Command |
| --- | --- | --- |
| Uses a bundler (Vite, webpack) or TypeScript | Vitest | `npx vitest run` |
| Plain Node.js scripts, no bundler | Node.js test runner | `node --test` |
| WordPress | The runner in `@wordpress/scripts` | `npx wp-scripts test-unit-js` |

Use the project's runner when it already has one.
Browser tests with Playwright are in the `web-testing` skill.

## Rules

1. Test each calculation, validation, and state change. Keep these in pure functions, so the tests need no browser.
2. Test the limits and the failure paths, not only the normal path.
3. Test parsed input with valid, invalid, missing, and extra fields.
4. Test async code for success, rejection, time-out, and cancellation.
5. Test that a late response does not replace a newer one.
6. Replace network calls with test doubles in unit tests. Do not call real services.
7. Do not use fixed waits. Use the runner's fake timers.
8. Run the linter, the formatter check, and `tsc --noEmit` alongside the tests.
9. Record the commands, exit codes, test counts, Node.js version, and tested commit.
