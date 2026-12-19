---
name: web-testing
description: Automated and manual browser testing for web interfaces - functional tests with Playwright, accessibility with axe and manual checks, and performance with Lighthouse. Use when writing or running browser tests, automating QA cases, checking accessibility or page speed, or setting up these tools in a project.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Web testing

**Goal:** prove in a real browser that each feature works, that each person can use it, and that the pages meet the performance budget.

## Choose the test

| Task | Read | Tool |
| --- | --- | --- |
| Test what a user does and sees | [references/functional.md](references/functional.md) | Playwright |
| Test accessibility | [references/accessibility.md](references/accessibility.md) | axe, keyboard, screen reader |
| Test page speed | [references/performance.md](references/performance.md) | Lighthouse |
| Check each image's size, format, weight, and loading | [references/images.md](references/images.md) | [scripts/check_images.mjs](scripts/check_images.mjs), with Playwright |
| Look at, debug, or measure a page while you build it. This is not a test. | [references/devtools-for-agents.md](references/devtools-for-agents.md) | Chrome DevTools for agents |

To test a component from a `ui-*` skill, start from [assets/component.spec-template.ts](assets/component.spec-template.ts).
Name the copy `<component>.spec.ts`. Change the case ID, the URL, and the component locator. Add the checks from the component's reference file.
The tools and their install commands are in [tools.json](tools.json).
A framework skill can add helpers, such as the WordPress Playwright utilities in the `wordpress` skill.

## Rules

1. Before you test, run the `preflight` skill's script. When a required tool is missing, stop and ask the project owner to install it.
2. Test a local or disposable site. Run tests that change data on production only with the owner's written approval.
   After a release, read-only smoke tests on production are normal. They check that the site loads and that a user can log in.
3. Use test accounts for each role, and synthetic data. Never use real customer data.
   For an interface permission case, test the action with an allowed account and check the specified control state with a denied account.
4. Put the QA case ID at the start of each automated test name: `JAMES-001-Q03: export shows only own records`.
5. Mark each QA case that a test covers as Automated, with the test file and the test name.
6. A test must check a result. A test that only opens a page proves nothing.
7. Record each run in the QA document: the commit, the command, the exit code, and the result.
8. A Chrome DevTools for agents session is not proof that a QA case passes. Prove each QA case with a test or a recorded manual check.
   Start DevTools for agents with `--isolated`. Never connect it to the owner's own browser without written approval.

## Done when

- Each QA case marked Automated has a passing test.
- Each page and each screen state has an axe scan with no violations.
- The manual accessibility checks in [references/accessibility.md](references/accessibility.md) are recorded.
- Public pages meet the performance budget, when the project has one.
- The image checker reports no open problems on the main pages. Each image file problem is fixed, or the owner accepted it. See [references/images.md](references/images.md).
