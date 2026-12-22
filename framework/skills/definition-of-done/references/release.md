# Releases

**Goal:** each release is built from reviewed code, can be undone, and has a person's approval.

## Before the release

1. Build the release from the exact commit that passed review and tests. Use the locked package versions.
2. Record the commit, the build command, the tool versions, and the name of each release file.
3. Write the release test report. See [test-records.md](test-records.md). For a web project, put the image report beside it. Each image file problem is fixed, or the owner accepted it. The `web-testing` skill has the rules.
4. Update the version and the changelog with the `docs-repository` skill.
5. Read the current project brief before deciding the release scope. List each Provisional and Conflict entry and design choice in `docs/project/patterns.md` in the release test report. The owner accepts each entry, or approves the release with it open.
6. A person approves the release. Approval to merge is not approval to release.

## Data migrations

1. Back up the data before a migration that changes or deletes stored data. Test the restore first.
2. Test the migration on a copy of the data, with the same database engine and version.
3. Write the steps to go back. When a migration cannot be undone, say so, and get approval for it.
4. When old and new code run at the same time during a deployment, both must work with the new data.

## Feature flags

Use a feature flag only to release a feature in steps, or to turn it off without a new release when it fails.

1. Record each flag in the settings register, with its owner, its default, and the date to remove it.
2. Test the feature with the flag on and with the flag off.
3. Never use a flag to hide a defect or to skip a security check.
4. Remove the flag and the old code when the feature is stable.

## After the release

1. Record the released commit, the version, the release files, and the migration results.
2. Never replace a published release file with a different file under the same version.
3. Check that the release works in production with the owner's approved checks.
