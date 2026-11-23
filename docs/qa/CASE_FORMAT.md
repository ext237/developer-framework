# Permanent QA Case Format

**Scope:** Approved, repeatable QA behaviors with stable case IDs.

Use the shared documentation guide for approved paths and descriptive filenames.
Cases may be embedded in a small requirement or stored in a companion QA document.
Use a stable case ID. Never give a different behavior an existing ID.

## Required case fields

| Field | Required content |
| --- | --- |
| Title | Stable QA case ID and one observable behavior |
| Source | Approved requirement IDs and source revisions |
| Preconditions | Required application state and test environment |
| Actor | Verified identity, role, scope, and effective permissions |
| Fixture | Synthetic data and safe expected values |
| Procedure | Numbered actions in execution order |
| Expected result | Correct output, denial, side effects, and error behavior |
| Negative cases | Unauthorized, invalid, stale, or failed requests as applicable |
| Automation | Actual executable test names, or NOT IMPLEMENTED |
| Human QA | Required manual checks, or the reason they do not apply |
| Evidence | Required observable output and protected log references |
| Defects | Related defects or review findings |

## Case writing rules

1. Describe only behavior that an approved requirement defines.
2. Give each procedure step one action.
3. Use exact terms from the approved project specification.
4. Do not invent production users or customer records.
5. Confirm that a forbidden response does not contain protected data.
6. Keep the expected result unchanged when a test fails.
7. Use Git history or saved versioned files to track case changes.
8. Store execution outcomes separately from the permanent case.

## Test execution record

Use `docs/qa/RESULT_SCHEMA.json` for structured test results.
Include the QA case revision, tested revision, actual result, environment, and redacted evidence.
Do not mark an unexecuted test as PASS.

For Git, record commit_sha. For directory projects, record snapshot_manifest and its snapshot_sha256.
Keep the manifest and its referenced file hashes with the execution evidence.
