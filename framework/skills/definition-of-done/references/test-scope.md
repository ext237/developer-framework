# Test scope

**Goal:** each change runs the tests that can find its defects, and nobody calls a partial run a full regression test.

## When to run which tests

| When | Run |
| --- | --- |
| While you code | The tests for the code that you change |
| When the task is done | Those tests, the tests of the code that calls it, and the smoke tests |
| Before the merge | Each check in the "Done means" table, on the final commit |
| Before a release | The full automated set, and the manual checks in the release plan |
| After the final commit changes | The checks that the new commit affects, again |

Start with the tests of the review scope: the changed code, the code that calls it, and the code that it calls. The `code-review` skill's procedure step 1 finds the scope. Run the full set only where this file says so.

## Make the set larger for risky changes

Run more than the tests of the changed code when the change touches one of these:

1. Login, permissions, tokens, or secrets.
2. A data migration, or a change to stored data.
3. Shared code: a design token, a shared component, an API contract, or a library that other modules use.
4. Network exposure, such as a new route or a new outside service.

For these changes, run the tests of each module that uses the changed code, and the full SEC set for the feature.
When a failure shows a wider problem, add the tests of the other affected modules.
Record the tests that you chose and the tests that you left out, with the reason.

## What a run proves

1. A run proves only the tests that ran. Check the count of tests that ran, not only the exit code.
2. A required test that was skipped did not pass. Record it as NOT RUN.
3. Call a run "full regression" only when the full automated set ran.
4. A missing tool does not lower the risk. A required check that cannot run is BLOCKED.
