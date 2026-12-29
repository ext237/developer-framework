# Git for agent work

**Goal:** agents work at the same time without a conflict, and each review and test is tied to one commit.

The merge and release rules are in the `definition-of-done` skill. This file covers the branches, and the work before the merge into `main`.

## Worktree environment readiness

A separate worktree prevents cross-agent file contamination, but it does not prove that the agent can build or test there. Before a long parallel or outside-agent task, run one representative build and one representative test in that exact worktree and sandbox.

Keep compiler, build, package-manager, test-runner, cache, and temporary paths agent-specific and inside approved writable locations. Record the worktree, sandbox or environment, commands, results, cache and temporary paths, and repairs. Stop the task on readiness failure. Repair paths or permissions before the real task begins, and never disable sandbox isolation by default.

## Branches and worktrees

1. Never do the work on `main`, on a milestone branch, or on another protected branch.
2. Give each task its own branch. Name it with the task ID: `james-004-t02-record-task-changes`. In a development round, start it from the feature branch. See "Milestone branches".
3. When two agents edit files at the same time, give each its own worktree:

    ```sh
    git worktree add ../james-004-t02 -b james-004-t02-record-task-changes
    ```

4. Remove the worktree after the merge: `git worktree remove ../james-004-t02`.
5. At merge, a reviewer, QA, or security agent works at the final commit of the change. It does not commit to the developer's branch.

## Milestone branches

**Goal:** the coordinator merges finished work without a wait. Nothing reaches `main` before the full tests and reviews.

These rules apply to a development round: the work of one milestone in `PROJECT.md`. They do not apply to a bug fix. The owner decides the branch, the reviews, and the merge of each bug fix. A defect that a review or QA finds in milestone work is part of the round. Fix it on the branch of its feature.

1. At the start of a milestone, make its branch from `main`: `milestone-1`, `milestone-2`, and so on.
2. Make each feature branch from the milestone branch. Name it with the feature ID: `james-004-history`.
3. Make each task branch from its feature branch, as "Branches and worktrees" says.
4. The coordinator merges a task branch into its feature branch, and does not ask the owner. All of these must be true:
    - `check_handback.py` passed on the **Done** hand-back;
    - the hand-back records the task status and any tests that ran.
5. When each task of a feature is Done, the coordinator merges the feature branch into the milestone branch. The same checks apply, on the final commit of the feature branch.
6. Use `git merge --no-ff`. Write the task ID or the feature ID in the merge message: `Merge JAMES-004-T02: record task changes`.
7. Only the people on the **Who can merge:** line of `AGENTS.md` merge a milestone branch into `main`.

### Merge a milestone into main

A milestone merges into `main` only when each of these ran on the final commit of the milestone branch, and passed. Complete the milestone tests before work starts on the next milestone.

1. The full automated test set, and `merge_checks.py`.
2. For each feature: the code review, the QA run, and the security review. No Blocking or Major finding is open.
3. The owner's own QA: the try-outs of the milestone. See "Try-outs for the owner" in [coordinator.md](coordinator.md).

Review each feature on its own, not the full milestone. A reviewer reads a large change less well. The merge commit `M` of a feature on the milestone branch gives its change. Give the reviewer `M^1` as the base and `M` as the branch.

When the work of a milestone is done, remind the owner before the merge. List each item above that did not run. Then ask for approval to run them. Example: "Milestone 1 is ready for its tests. Before it can merge into main, it needs the full tests, the code review, QA, and the security review of each feature. You also need to do the try-outs. Do you want me to run the tests and the reviews? Don't forget, you have to say "test" or the run will fail."

## Commits

1. Make small commits. Each commit is one complete step.
2. Write the task ID or the defect ID in each commit message.
3. Record the base commit and the final commit in the hand-back.
4. When the final commit changes after a review or a test, repeat the affected reviews and tests before the milestone is complete.

## Limits

1. An agent never changes branch protection, required checks, or approval rules without the owner's written approval.
2. An agent never runs `git push --force` on a shared branch.
3. When the project has no branch protection, write that in `AGENTS.md`. Do not say that a written rule is enforced.
4. Move or rename folders only in a change that also updates the imports, links, builds, and tests. Do not leave old copies.
