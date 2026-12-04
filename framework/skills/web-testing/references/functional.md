# Functional tests with Playwright

**Goal:** each automated test does what a user does and checks what a user sees, with the same result on each run.

## Set up

1. Install with the commands in [../tools.json](../tools.json).
2. Put the tests in `tests/e2e/`, or in the folder that the framework skill names.
3. Set `baseURL` in `playwright.config.ts` to the local site, such as `http://localhost:8888`.
4. Turn on traces for failed tests: `use: { trace: 'retain-on-failure' }`.
5. Add `test-results/` and `playwright-report/` to `.gitignore`.
6. Copy the report of each test run into its run folder in `.agents/runs/`. The `definition-of-done` skill gives the layout.
7. Set `baseURL` to a local or test site. Use a production site only for read-only smoke tests, with the owner's approval.
8. Install only the browsers that the project tests: `npx playwright install chromium`.
9. Check the setup once: add a test that must fail, and run it. It must fail. Then delete it.

## Write each test

1. Write one test for each QA case marked Automated. Start the test name with the case ID.
2. Find elements as a user does: `getByRole()`, `getByLabel()`, and `getByText()`. Use CSS selectors only when no role or label exists.
3. Check results with `expect()`. Playwright waits for the result, so do not add fixed waits such as `waitForTimeout()`.
4. Make each test independent. Each test creates its own data and does not depend on another test.
5. Log in once per role with a setup project and saved storage state. Do not log in through the form in each test.
6. Test the denied user too. Check the refusal message and that the data did not change.
7. Keep test data synthetic. Give it a unique marker value, so a test can find a leak.
8. After a partial page update, test the content, the focus, and the browser history. Also test an error from the server.
9. Test what the browser keeps after logout: no protected page shows with the Back button.

Example:

```ts
import { test, expect } from '@playwright/test';

test('JAMES-001-Q03: export shows only own records', async ({ page }) => {
    await page.goto('/wp-admin/admin.php?page=acme-export');
    await page.getByRole('button', { name: 'Export' }).click();
    await expect(page.getByRole('table')).toContainText('own-record-marker');
    await expect(page.getByRole('table')).not.toContainText('other-owner-marker');
});
```

## Run

| Task | Command |
| --- | --- |
| Run all tests | `npx playwright test` |
| Run one test by case ID | `npx playwright test -g "JAMES-001-Q03"` |
| See the browser while it runs | `npx playwright test --headed` |
| Open the last report | `npx playwright show-report` |
| Open a failed test's trace | `npx playwright show-trace <trace.zip>` |
| Record actions to start a new test | `npx playwright codegen <url>` |

## When a test fails

1. Open the trace. It shows each step, the page, and the network.
2. Find whether the product or the test is wrong.
3. Do not change the expected result to make a test pass. Report a product defect.
4. Do not retry a failing test until it passes. A test that passes only sometimes is a defect.
