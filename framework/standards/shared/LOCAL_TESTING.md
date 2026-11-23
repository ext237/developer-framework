# Local Test Execution

**Scope:** Local automated tests, security checks, QA evidence, and failure diagnosis.

## Prepare a safe test run

1. Identify the test commands published by the active project build system.
2. Confirm that the required runtimes, databases, and dependencies are installed.
3. Use synthetic data and credentials with no production privileges.
4. Confirm that a failing command returns a nonzero exit code.
5. Confirm the test target, active Git branch, and exact commit.
6. Keep each concurrent run in an isolated worktree and data environment.

## Execute and record results

1. Run the direct tests for the assigned change.
2. Run affected integration, security, and regression tests.
3. Run the applicable review and acceptance gates in [DELIVERY_GATES.md](../agents/supervisor/DELIVERY_GATES.md).
4. Record each command, tool version, start time, and observed exit status.
5. Record redacted logs and relevant correlation IDs for failed operations.
6. Link the test results to permanent QA case IDs and the tested commit.
7. Record human QA separately from automated QA.
8. Mark a missing runner or unexecuted test NOT VERIFIED.

## After failure

1. Save the observed error and the conditions that reproduce it.
2. Check the relevant application log through an approved reader.
3. Confirm that diagnostics do not expose protected values.
4. Create a blocking review finding or a linked defect Issue.
5. Fix the cause and add a regression test when appropriate.
6. Reset the disposable test environment.
7. Rerun the affected tests against the new final commit.

Do not change an expected result to match an incorrect implementation.
Do not run destructive tests against production systems.

## Adversarial and resource checks

1. Include concurrency, stale state, and timeout cases when the work affects them.
2. Test untrusted files and URLs without using production data or external targets.
3. Verify client cache isolation and permission-based invalidation when applicable.
4. Record the approved CPU, memory, and network limits for affected operations.
5. Check real browser loading and state preservation for changed web flows.
6. Run agent prompt-injection tests when tools process external task data.
7. Keep active scans within the approved disposable environment.

## Security prerequisites and failure gates

1. Confirm that local HTTP services bind only to `127.0.0.1`.
2. Confirm that internal services reject unexpected Host authority values.
3. Verify internal-tool authentication and denied access before security scans.
4. Run the approved CORS, CSRF, form-tampering, injection, and penetration checks.
5. Follow [SECURITY_TEST_SETUP.md](../agents/security/SECURITY_TEST_SETUP.md) when a required security framework or scanner is missing or cannot run.
6. Request human approval before installing the missing security tool.
7. Mark a required but unavailable security test as FAIL at its acceptance gate.
8. Stop acceptance until the required check executes successfully.
9. Never change a service to `0.0.0.0` solely to make a scanner reach it.

## File placement verification

1. Run `python3 tools/check_project_layout.py` after adding or moving paths.
2. Check that tests are stored with their owning source or test project.
3. Confirm that generated outputs and log files are not tracked.
4. Confirm that runtime data cannot be served from the public directory.
5. Record the native layout review as PASS, FAIL, or NOT VERIFIED.
6. Do not treat a passing generic checker as proof of native project layout.

## Code formatting and identifier checks

1. Read the technology guide to select each required native tool.
2. Confirm that its version and configuration match the approved project.
3. Run formatting in check mode. Do not silently rewrite unrelated files.
4. Run native naming and lint checks for the modified language.
5. Verify any allowed identifier exception against the approved contract.
6. Record a mandatory tool that cannot run as FAIL at the acceptance gate.
7. Never claim the generic structure checker verifies naming or formatting.

## Pre-merge verification

1. Confirm the test job ran against the exact pull request commit.
2. Recheck all direct and transitive dependencies against fresh vulnerability advisories.
3. Run the approved secret scan on the diff and applicable tracked history.
4. Confirm independent security and performance review evidence is linked.
5. Reject skipped tests and false success statuses from tools that never executed.
6. Record each required status check outcome using [CI_REQUIRED_CHECKS.md](../agents/supervisor/CI_REQUIRED_CHECKS.md).
7. Do not mark any required job as passed from a proposed command alone.
8. Stop merging if the security test tool is not installed, configured, or usable.
