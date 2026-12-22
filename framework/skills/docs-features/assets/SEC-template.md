# PROJ-000-SEC: Feature name

[One sentence: the security tests for the feature, for the security agent and the owner.]

**Status:** Draft
**Approved by:** Not approved.

Replace `PROJ-000` with the feature ID, and `Feature name` with the feature's name. Save the copy as `PROJ-000-SEC.md` in the feature folder. Delete this line.

## Threat summary

Link the project threat summary when it exists. State the differences and any narrower scope for this feature. Do not add an attacker that the project summary puts out of scope.

**Protected data:** What an attacker wants.
**Actors:** Who uses the feature, and who must not.
**Trust boundaries:** Where untrusted input enters.
**Permitted test scope:** The systems and accounts that testers can use.

## Cases

**PROJ-000-S01** A denied account cannot export records.

**Covers:** PROJ-000-R02
**Source:** feature spec
**Type:** Automated (`tests/path/file`, `test_export_denied`)
**Preconditions:** Use a test account without export permission and a synthetic record.

1. Call the protected export operation as the denied account.

**Expected:** The operation returns `permission_denied`. It returns no export file or record data.

## Not tested

| Area | Reason |
| --- | --- |
| Rate limits | Example: the feature has no login or form. |

## Findings

| Finding | Case | Impact | Recommendation | Defect | Status |
| --- | --- | --- | --- | --- | --- |
| One-line summary. | PROJ-000-S01 | What an attacker can do. | The fix. | Link | Open |

## Results

Leave the table empty until the first run. Add one row for each run of each case. The `definition-of-done` skill explains the cleanup and the reviews.

| Case | Date | Commit | Result | Duration | Run | Defect |
| --- | --- | --- | --- | --- | --- | --- |
