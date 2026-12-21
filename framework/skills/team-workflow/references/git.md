# Git for agent work

**Goal:** agents work at the same time without a conflict, and each review and test is tied to one commit.

The merge and release rules are in the `definition-of-done` skill. This file covers the work before the merge.

## Branches and worktrees

1. Never do the work on `main` or on another protected branch.
2. Give each task its own branch. Name it with the task ID: `james-004-t02-record-task-changes`.
3. When two agents edit files at the same time, give each its own worktree:

    ```sh
    git worktree add ../james-004-t02 -b james-004-t02-record-task-changes
    ```

4. Remove the worktree after the merge: `git worktree remove ../james-004-t02`.
5. At merge, a reviewer, QA, or security agent works at the final commit of the change. It does not commit to the developer's branch.

## Commits

1. Make small commits. Each commit is one complete step that builds and passes its tests.
2. Write the task ID or the defect ID in each commit message.
3. Record the base commit and the final commit in the hand-back.
4. When the final commit changes after a review or a test, run the review and the tests again.

## Limits

1. An agent never changes branch protection, required checks, or approval rules without the owner's written approval.
2. An agent never runs `git push --force` on a shared branch.
3. When the project has no branch protection, write that in `AGENTS.md`. Do not say that a written rule is enforced.
4. Move or rename folders only in a change that also updates the imports, links, builds, and tests. Do not leave old copies.
