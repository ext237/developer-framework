# CI for agent work

**Goal:** the checks run on each change, and a failed check stops the merge.

CI is the owner's choice. Without CI, the agents run the checks locally and record them in the hand-back.

## Choose the checks

Run each check that the change affects. Use the commands from the skills and from `AGENTS.md`.

| Check | Run when |
| --- | --- |
| Unit and acceptance tests | Each change |
| Lint, format, and type checks | Each code change |
| Security tests and secret scan | Each change |
| Dependency review | A dependency changes |
| Performance checks | The task says "Measure" for performance |
| Repository documents | Each change. The `docs-repository` checker. |
| Feature and task documents | A document in `docs/features/` changes |

## Read the results

1. A skipped, cancelled, or empty check is not a pass. Treat it as NOT RUN.
2. A check that passed on a retry is flaky. Record it as a defect.
3. A result counts only for the commit that it tested.
4. Read the log of each failed check. Do not report a failure from its name only.

## Set up CI

1. Ask the owner before you add or change a CI workflow file.
2. Give each job the smallest permissions it needs. Never give production credentials to a job that runs code from a branch.
3. After setup, push a change with a failing test. Confirm that the merge is blocked.
4. When the platform cannot block the merge, write that in `AGENTS.md`.
