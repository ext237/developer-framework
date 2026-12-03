# Changelog and versions

**Goal:** a user reads one section and knows what changed in a release and what they must do before they update.

The changelog follows Keep a Changelog 1.1.0: https://keepachangelog.com/en/1.1.0/

## Changelog rules

1. Put the newest release first. Keep an `## [Unreleased]` section at the top for changes not yet released.
2. Write for users, not for developers. Say what changed for the user, not which file changed.
3. Do not copy the Git commit list into the changelog.
4. Group changes under these headings: Added, Changed, Deprecated, Removed, Fixed, Security.
5. Mark a change that breaks compatibility with **Breaking**. Give the steps to update.
6. Add the change to Unreleased in the same pull request as the code.
7. At release, rename Unreleased to the version and the date: `## [1.4.0] - 2026-12-03`. Add a new empty Unreleased section.
8. Do not add a version heading before the release. Do not guess a release date.
9. An empty Unreleased section is correct. Leave it empty until a change is made.
10. Do not change the notes of a published release, except to fix an error. Say what you fixed.

## Version numbers

1. Use the project's version scheme. When there is none, use Semantic Versioning: https://semver.org/spec/v2.0.0.html
2. Keep the version in one place, such as the package manifest. Read it from there in the build and the app.
3. When the version changes, change the README and the changelog in the same pull request.
4. An API has its own version when its changes do not follow the app's version. The `http-api` skill covers API versions.
5. Never publish a different file under a version that is already published.

## Sections

The checker looks for an `Unreleased` heading in `CHANGELOG.md`. It also checks that each version heading has a date in `YYYY-MM-DD` form.
