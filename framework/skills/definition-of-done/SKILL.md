---
name: definition-of-done
description: The final check before a change counts as done and can merge - test results for the exact commit, independent review, open defects, documents, and who can merge or release. Also where test run records and release test reports are kept, and the QA report that agents hand to each other. Use at the end of a task, before a merge or a release, when handing test results to another agent, or when looking for test records.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Definition of done

**Goal:** a milestone merges into `main` only when each required check ran on the exact code that merges, and passed.

Task and feature merges into the milestone branch can precede milestone tests. Record tests that did not run as NOT RUN. Complete the required milestone tests before starting the next milestone.

## Always apply

1. A test result counts only for the commit that it tested. When the code changes after a test, run the affected tests again.
2. A required check that failed, was blocked, or did not run stops the milestone merge into `main`. Never report it as passed.
3. A test that failed and then passed on a retry is not a pass. Record both results, and find the cause.
4. The author of a change does not approve or merge it. The project's `AGENTS.md` names who can merge into `main`.
    In a development round, the coordinator merges task and feature branches into the milestone branch. The `team-workflow` skill's `references/git.md` gives the rules.
5. A merge is not a release. A release, and each change to production, needs a person's approval.
6. Report each check that did not run, and why. Do not leave it out. When a tool is missing, stop all work and ask the owner, as the project's `AGENTS.md` says.

## Done means

| Check | The skill that defines it |
| --- | --- |
| The change does what the requirements say, and nothing more | `code-review` |
| An independent reviewer accepted the change, with no open Blocking or Major findings | `code-review` |
| Gitleaks found no secret in the change, and `check_diff.py` gave no CR16. Each change, also with no security review. Nobody can accept a found secret | `security-review`, `code-design` "Secrets" |
| Each QA case and each SEC case for the change passed on the merge commit | `docs-features`, `web-testing`, `security-review` |
| For a task in manual-verification mode: the owner approved the mode in writing, and a person recorded PASS for each manual case | `docs-features` `references/qa.md` |
| Each defect that the change fixes is closed by someone other than the author | `defects` |
| No open defect blocks the change | `defects` |
| The pull request states the performance impact, with measurements when needed | `performance` |
| Logs have no secrets or personal data, and errors are logged once | `logging` |
| The documents match the change | `docs-repository`, `docs-project`, `settings` |
| The tools ran, and nothing required was missing | `preflight` |
| For a web project: the image report has no open image file problem. The owner fixed or accepted each one | `web-testing` |
| For web interface code, when configured: the generic UI detector ran, or the owner said no | `ui-design` |
| For a change to interface code: each pattern entry that the change added or changed is in the report to the owner | `docs-project` |
| The test run record exists, and the pull request has its summary | [references/test-records.md](references/test-records.md) |
| For a milestone merge into `main`: the full test set passed, and each feature had the code review, QA, and security review. The owner did the try-outs | `team-workflow` `references/git.md` |

## Authoritative check evidence

When a linter or mechanical checker can express the task's goal, completion evidence must identify the tool and version, rule or rule set, configuration, scope, command, initial result, final result, and any approved exclusion or baseline. The reviewer must be able to run the same command and obtain a comparable result.

A manual search may support investigation, but it does not replace the configured checker as the completion standard. If no existing checker can express a recurring goal, the project must use one shared custom checker or test and record why it was needed.
## Merge checks

[scripts/merge_checks.py](scripts/merge_checks.py) runs the checks that apply to the change. They are the secret scan, the checker of each installed skill, and the lint checks of the Claude Code hooks. They also include each project test that has a test header. The script ends with one summary line: PASS, BLOCKED with each failed check, or STOPPED with each missing tool.

The runner uses [scripts/bounded_run.py](scripts/bounded_run.py) to limit each Python test file to 900 seconds. Set a shorter limit with `--python-test-timeout`. A mechanical Python test has a 300-second target. A test above that target needs investigation. A timeout is a failure, not a pass. These Python limits do not apply to other tests.
The runner stops its own process group on timeout. On POSIX, it also stops remaining group members after the command exits. On Windows, timeout cleanup uses `taskkill /T /F`. Tests must clean up their own background work on each platform.
An independently detached process can escape process-group cleanup. On Windows, a child that outlives an already exited parent is not covered by `taskkill`. Report cleanup that cannot be verified.

### Windows cleanup fix

This fix is not implemented. Use a Windows Job Object for each Python test run. Create the test inside the job before it starts running. Configure `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`. Do not let child processes break away. Keep the job handle in the orchestrator, not the test.

Close the job at timeout and when the run ends. This stops processes still in the job, even after the test parent exits. Preserve the test output and report a timeout as a failure. If job creation or assignment fails, report the failure. Do not claim cleanup succeeded.

On Windows, verify a timed-out parent and child, a child that outlives its parent, and an unrelated process. Verify cleanup when the orchestrator exits. Do not close the cleanup issue until the implementation is verified. See [Microsoft's Job Object documentation](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects).

1. Run `scripts/merge_checks.py` when the owner requests it and at the end of a milestone. Report the summary line.
    A check can pass with warnings, such as a CHECK result for the reviewer or a checker that did not run. The script adds each new warning to `.agents/warnings.md`. When the summary gives a count of warnings, tell the owner one time in the session. Tell the owner that the warnings need a review before the release. Do not delete a warning yourself.
When a scheduled build is part of the required checks, a successful build is not evidence that warnings were reviewed. Capture compiler warnings with the build result and compare their details with a comparable baseline from the same configuration when available. Surface new warnings, investigate those caused by the change, and record unresolved warnings with their reason. If no comparable baseline exists, record that the comparison is unavailable.

Do not require an additional clean build before and after every task solely for warning comparison. Use existing scheduled build output and the project's normal build rules.
2. The script finds each tool before any check runs. When a tool is missing, no check runs, and the script stops. Then stop all work, and ask the owner, as the project's `AGENTS.md` says.
3. Setup can install [assets/pre-push-template.sh](assets/pre-push-template.sh) as `.git/hooks/pre-push`. Then the checks run before each push, also when the owner pushes without an agent.
4. When you add a test, give it a test header. In its first 10 lines, in comments, name its tools and its command:
    ```js
    // needs: node, @axe-core/playwright
    // run: npx playwright test tests/wcag/contrast.spec.js
    ```
    A tool is a program, or a package in `node_modules/`, `.venv/`, or `vendor/`. Nothing else needs a change.
5. `git push --no-verify` skips the hook. Say why in the pull request.

## Test records

Agents and people find each test record in one of these places:

| What | Where | In Git |
| --- | --- | --- |
| Each test run: the QA report, the runner output, screenshots | `.agents/runs/<date>-<feature ID>-<role>/` | No |
| A row for each run of each QA and SEC case: result, duration, and defect | The Results table in the feature's QA and SEC documents | Yes |
| The test report for each release | `docs/releases/<version>-test-report.md` | Yes |
| Each defect found during development | The feature's `<feature ID>-DEFECTS.md` | Yes |
| Each security defect | The place on the **Security defects:** line of `AGENTS.md` | No |
| Each bug report after release | GitHub issues, or `docs/defects/` | Issues: not in Git |

Read [references/test-records.md](references/test-records.md) before you write a test run record, a release test report, or a hand-off to another agent.

Read [references/coverage-runs.md](references/coverage-runs.md) before each automated QA run or security run. Each run reads the coverage record of the last run, and writes its own.

## Which tests to run

Read [references/test-scope.md](references/test-scope.md) to choose the tests for a change, and to decide when to run the full set.

## Releases

Read [references/release.md](references/release.md) before a release, a data migration, or a change to a feature flag.
