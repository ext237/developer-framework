# Performance opportunities

**Goal:** find the changed code that is slower than necessary, and prove each faster version with a benchmark before you report it.

The `performance` agent uses this file in the review stage. A developer can use it to test a theory before coding.

## Scope

1. Read only the diff between the base commit and the final commit, and the code that the diff calls. Do not scan the full codebase.
2. Look at the code that runs often, or that works on data that can grow.
    Examples: loops, queries, requests, file reads and writes, jobs, and lists on a page.
3. For front-end code, also look at the page weight, the images, and the scripts that block the page.
    Also look at the work that the page does each time that it renders.
4. Skip code that runs one time at start, or only on a rare administrator action, unless the owner asks.

## Sort each opportunity

| Kind | Example | What you do |
| --- | --- | --- |
| Clear pattern | A query in a loop, a list without a limit, or a call without a timeout | The `reviewer` owns these checks. Do not report a finding. When you measured the cost, give the measurement under "For other reviewers". |
| Slower than the base | The change makes an action slower than the base commit. | Measure the base commit and the final commit. Report a Major finding when the result goes over a budget, or is 20% or more slower. |
| Theory | A different algorithm, one batch call, a cache, lazy loading, or a newer API | Test it with a benchmark. Report an Advisory finding only when the benchmark proves the gain. |
| Not proven | The gain is less than 20%, the results are not the same, or the benchmark did not run | Do not report a finding. Add one line to the **Tried** list. |

The project can set a different limit than 20%, as [measuring.md](measuring.md) says.
A newer API is not a finding by itself. Report a deprecated API only when its owner publishes the deprecation. Give the link.

## Test a theory

1. Work in `.agents/runs/<task ID>/performance/`. Do not edit the source, the tests, or the settings.
2. To measure the base commit, make a worktree in the run folder: `git worktree add .agents/runs/<task ID>/performance/base <base commit>`.
3. Put the current code in a `baseline` file and the faster version in a `candidate` file. Import other project code. Do not copy it.
4. Before you compare the speed, prove that the candidate gives the same result as the baseline. Use the same input, the bad values, and the limits. A faster wrong result is not a result.
5. Use sample data of a real size. Never use real customer data.
6. Use a benchmark tool that the project has, or a timer in the language's standard library. Examples: Python `timeit`, JavaScript `performance.now()`.
7. Ask the owner before you install a benchmark tool. Give the name, the version, the reason, and the install command.
8. For a page, measure in a browser with the `web-testing` skill's `references/performance.md`. Record the page, the device settings, and the metric.
9. Run each version several times, as [measuring.md](measuring.md) says. Record the median, the 95th percentile, and the memory when the change can affect it.
10. Write the candidate as a patch file in the run folder, `candidate.patch`. Do not apply it. The developer applies it after the owner agrees.

## Report

Use the hand-back format in the `team-workflow` skill, with the area "Performance". For each finding, give:

1. The file and the line.
2. The change in one sentence.
3. The median and the 95th percentile, before and after, with the data size.
4. The command that runs the benchmark, and the run folder.
5. The patch file, for an Advisory finding.

Add the **Tried** list: one line for each theory that you did not prove, with the result. Then the next agent does not try the same theory again.
