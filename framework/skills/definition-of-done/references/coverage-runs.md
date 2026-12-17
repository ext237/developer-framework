# Coverage-guided test runs

**Goal:** each QA run and each security run reaches the code that the last run did not reach. A run tells the next run what it did not test.

The cases from the feature spec stay the acceptance tests. Coverage-guided tests are extra tests. They do not replace a QA case or a SEC case.
Work in manual-verification mode (the `docs-features` skill's `references/qa.md`) has no coverage tool. Use this file only for the parts that have automated tests.

## Before the run

1. Read the coverage record of the last run: `coverage.md` in its run folder. Use the last run of the same role, for the same feature or codebase.
2. Run the saved regression inputs first. They are the inputs that made a test fail in an earlier run.
3. Make a list of the code that the last run did not reach. Write or change tests for that code first.
4. Get the time or cost limit from the handoff. Stop at the limit, and record the code that you did not reach.

## Write the tests

1. Prefer property tests with generated inputs to one fixed value, where the language has a tool for them.
2. Keep a new or changed test only when the coverage increases, or when the test finds a defect.
3. Save each input that made a test fail as a regression test with fixed data, in the role's test folder. Do not delete it after the fix.
4. The QA and security agents still do not edit source code.

## After the run

Write `coverage.md` in the run folder:

1. The coverage tool, its version, and the command.
2. The files, functions, and branches that no test reached.
3. For a security run, the coverage grid (below).
4. Each new regression input, and its test.
5. The code that stays uncovered, and the reason. Example: the code is dead, or a test needs a live service.

## Security coverage grid

Line coverage alone is not enough for security: a line can run in a test, but no test tries the attack on it.
Track each area of the code against each weakness type.

| Weakness type | Examples of tests |
| --- | --- |
| Authorization | A denied user, and a changed record ID |
| Authentication | A logged-out request to each endpoint |
| Input and escaping | Script text, SQL text, a long value, the wrong type |
| Form tampering | An added protected field, a missing field |
| Request forgery | A state-changing request without a token or nonce |
| File paths and uploads | `../`, a double extension, a very large file |
| Secrets | A secret in a response, a log, or an error |
| External services | A failed service, a redirect, a private address |

The `security-review` skill's `references/testing.md` gives the full tests. A full audit can add a type for one codebase.

1. Give each cell one status: **Tested**, **Thin**, or **Not tested**. Give the evidence for each cell: the test names.
2. In the next run, write tests for the **Not tested** and **Thin** cells first.
3. A test task that finds nothing and gives no evidence of what it checked is shallow. Run it again one time. A zero result with no evidence is not proof of no weakness.
4. Each finding from these tests uses the proof rules in the `security-review` skill.

## Coverage tools

Use the `dependencies` skill before you add a tool. The owner approves each new tool.

| Language | Coverage | Property tests |
| --- | --- | --- |
| JavaScript and TypeScript | c8, or the coverage of the test runner | `fast-check` |
| PHP | PCOV, or Xdebug in coverage mode | Check the support of a library before you choose it |
| Python | coverage.py | Hypothesis |
