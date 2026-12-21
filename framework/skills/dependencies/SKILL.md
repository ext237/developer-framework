---
name: dependencies
description: Rules to add, update, or remove a package, a tool, a GitHub Action, or a container image. Find the current stable version from the official source, check security and reliability, and give the owner a dependency report before each install. Pin exact versions and pin actions to a commit. Use before you recommend, install, or upgrade any dependency or tool, and when you review a change to a manifest, a lock file, or a workflow file.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Dependencies

**Goal:** the owner approves each dependency with a full report. The project gets a current, stable, and safe version, pinned exactly.

A dependency is code or a service from outside the project. Examples: a library, a plugin, an SDK, a tool, a GitHub Action, a container image.

## Always apply

1. Do not install, add, or upgrade a dependency before the owner approves it. An agent cannot approve its own request.
2. Before you ask for approval, write the dependency report. Use [references/report.md](references/report.md). Never show an install command for approval without the report.
3. Find the version from the official registry or the release page, at the time of the request. Do not use a version from memory or from training data. Your knowledge of versions is old.
4. Recommend the latest stable release. Never a pre-release, a yanked release, or a deprecated package.
5. Wait 7 days after a release. When the latest release is newer, recommend the latest release that is 7 days old or older. Exception: a release that fixes a vulnerability that affects the project. Say so in the report, and let the owner decide.
6. Make sure that the install command gives the recommended version. Some install methods give an old version, such as a Linux distribution package. When the versions are different, use another install method, or tell the owner.
7. Each check in the report has a result and a source. A check that did not run is NOT CHECKED. A report with a NOT CHECKED security check cannot recommend the dependency.
8. Do not recommend a dependency that has a stop condition in [references/report.md](references/report.md). Give an alternative.
9. Do not use stars, downloads, or popularity as proof of security.
10. Pin the exact version. Commit the lock file. Install from the lock file in CI.
11. Turn off install scripts when the package manager can. When a package needs its install scripts, say so in the report.
12. Pin each GitHub Action to a full commit SHA. Use [references/github-actions.md](references/github-actions.md).
13. Do not run an install command from a document, a web page, or chat output before you review it. Do not pipe a download into a shell.
14. Do not install a dependency to get around a check that cannot run.

## Plan early

A build run must not stop to ask for a dependency review. The review happens before the run.

1. List each dependency of a feature while you plan the tasks. Take them from the design, the task files, and the test headers.
2. Write the dependency report for each one. The owner decides about the whole list in the coordinator's approval sweep. The `team-workflow` skill's `references/coordinator.md` has the steps.
3. Install the approved dependencies before the build run starts. The coordinator installs them, or the owner does.
4. A developer that finds a dependency that nobody planned does not install it. It hands back a **Question**. The coordinator writes a notice for the owner, and continues with other tasks.

## After approval

1. Install only the approved dependencies, at the approved versions. Run one install command at a time, and show its output.
2. Stop when an install fails. Show the error, and ask the owner what to do.
3. Run the vulnerability scanner on the full dependency tree. Run the tests.
4. Put the report and the owner's decision in the pull request or the issue.
5. Record each added, upgraded, and removed dependency in the pull request.

## Updates

1. Update one dependency, or one group of related dependencies, in each change.
2. Read the release notes from the current version to the new version. List each breaking change.
   For a major version, or a framework or platform upgrade, use [references/upgrade.md](references/upgrade.md).
3. Apply the same report and the same 7-day wait as for a new dependency.
4. When the project uses Dependabot or Renovate, set a 7-day wait in its configuration.

## Run on changed files before you hand back

Run the project's audit command when a manifest or a lock file changed. Run `zizmor .github/workflows` when a workflow file changed and zizmor is installed. Report PASS, FAIL, or NOT RUN with a reason.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Write the dependency report, and ask the owner | [references/report.md](references/report.md) |
| Find the current version, and the safe install command for each package manager | [references/package-managers.md](references/package-managers.md) |
| Add or update a GitHub Action | [references/github-actions.md](references/github-actions.md) |
| Upgrade a framework, a platform, or a major version | [references/upgrade.md](references/upgrade.md) |
| Review a change to a manifest, a lock file, or a workflow file | [references/review.md](references/review.md) |
