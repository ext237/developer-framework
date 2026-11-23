# Test execution and evidence

Read before running assigned checks.
Use the task's verification plan and approved environment.

## Execute

1. Confirm the target, selected tools, versions, data, and required permissions.
2. Use isolated test data and credentials without production privileges.
3. Keep concurrent runs in separate workspaces and data environments.
4. Run direct tests and affected integration or regression tests.
5. Follow the native test runner's commands and exit codes.
6. Record the source revision, case revision, command, environment, observed result, and evidence location.
7. Record human judgment separately from automated results.
8. Redact protected values from diagnostic logs.

Use a commit for Git projects and a saved file manifest with content hashes for directory projects.
Evidence must identify the exact files tested.

## Handle results

Use PASS only after execution meets the expected result.
Use FAIL for an observed failure, BLOCKED for missing prerequisites, and NOT RUN for pending execution.
A required FAIL, BLOCKED, or NOT RUN result prevents acceptance.
Use NOT APPLICABLE only with a recorded reason based on the affected behavior.
Retain prior evidence with its original revision.

Save reproduction details when a check fails.
Inspect approved diagnostics, correct the cause, reset test data, and rerun affected checks.
Keep expected behavior tied to approved requirements.
Expand regression coverage when a failure indicates wider impact.
Link each execution to stable QA or security case IDs.

## Environment

Use synthetic data and approved test targets.
Bind local-only services to loopback and check permitted Host values.
Security scans require the [security test setup](../agents/security/security-test-setup.md).
Keep active or destructive tests inside their authorized environment.
Record missing tools with a recommendation for resolving the gap.
