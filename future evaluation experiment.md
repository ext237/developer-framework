# Future Evaluation Experiment

## Purpose

We need to pursue this testing methodology as a way to improve the Frameworks project's ability to select the right LLM strength for each job or task.

The goal is not to use the strongest available model for everything. The goal is to learn when a smaller, faster, less expensive model is sufficient, and when a stronger model is justified because the task requires more reasoning, broader codebase understanding, recovery from failure, or adaptation to unfamiliar inputs.

## Reference

Xisen Wang, "Heuristic Learning as LLM Evaluation":

https://www.wangxisen.com/blogs/hl-for-llm-eval?utm_source=tldrai

## Core idea

The article describes an evaluation loop in which an agent:

1. Receives a real task.
2. Writes or modifies a program.
3. Runs the program against an automatic evaluation.
4. Reads the results.
5. Revises the program.
6. Repeats within a fixed budget.

The important idea is that the model is evaluated by the useful result it produces through this loop, not only by a one-time answer or by whether a narrow set of tests passes.

The article proposes measuring:

- Cost: time, tokens, and attempts before a useful result
- Usefulness: success on unseen cases and changed conditions
- Regression safety: whether earlier successes continue to work
- Efficiency: the size and runtime cost of the resulting program

The article also describes preserving successful programs as reusable starting points. In Frameworks, the equivalent could include lessons, test fixtures, known failure cases, repair patterns, and successful implementation examples.

## Why this matters to Frameworks

This methodology is directly relevant to Frameworks because the project is intended to coordinate different agents and model strengths efficiently. We need evidence for deciding whether a task should be assigned to a smaller local model, a stronger remote model, or a staged combination of models.

A model that completes a simple task quickly may be the right choice even if a stronger model could also complete it. Conversely, a model that produces code that passes the first example but fails on realistic variations may not be the right choice for that task.

The evaluation should therefore consider both the final result and the path required to reach it:

- Did the model produce a correct implementation?
- Did it work with realistic and unfamiliar inputs?
- Did it preserve previous successes?
- How many attempts were needed?
- How much time and model usage were required?
- Did the model recover effectively after a failed attempt?
- Did the final result create additional maintenance or review work?

## Methodology to pursue

### 1. Evaluate real outcomes, not only test completion

Tasks should be judged by whether the resulting feature works with representative files, data, or user workflows. This supports Frameworks' existing emphasis on real-file testing, end-to-end checks, and testing new input shapes.

A passing test suite remains important, but it should not be the only evidence when the task involves parsing, classification, file processing, user workflows, or other behavior where realistic inputs can expose problems.

### 2. Use changed-condition testing

After the implementation works on its original examples, test a small number of reasonable variations, such as:

- Different input sizes
- Missing or empty values
- Slightly different file structures
- Changed configuration values
- Unseen but valid examples
- Edge conditions that are likely to occur in real use

This helps identify solutions that were overfit to the example used during development.

### 3. Test regression preservation

An improvement is not useful if it breaks earlier successes. A task evaluation should record:

- What worked before the change
- What the agent changed
- Whether the original cases still work
- Whether the new cases work
- Whether any new warnings, failures, or security concerns appeared

### 4. Measure the repair loop

For selected tasks, record:

- Number of attempts
- Time to the first working result
- Total elapsed time
- Token or model usage where available
- Number of failed attempts
- Number of regressions
- Whether the agent recovered after failure
- Amount of human intervention required

These measurements can help determine whether a stronger model saves time overall, even if it costs more per request.

### 5. Preserve useful results

Successful evaluation should produce more than a score. Where appropriate, preserve:

- Reusable test fixtures
- Known failure cases
- Lessons learned
- Repair patterns
- Successful implementation examples
- Rules that allow future tasks to avoid repeating the same failure

This allows Frameworks to accumulate practical knowledge rather than treating every task as completely new.

### 6. Compare model strengths using the same task conditions

To learn which model strength is appropriate, comparable models should receive:

- The same task description
- The same project state
- The same supporting documents
- The same available fixtures
- The same time or attempt budget
- The same acceptance and variation checks

The comparison should focus on practical results, not simply on which model produces the longest or most sophisticated response.

A smaller model may be the best choice if it completes the task reliably with less time and usage. A stronger model may be justified if the smaller model repeatedly fails, requires extensive repair, cannot find the correct context, or creates regressions.

## Proposed lightweight experiment

This should begin as a limited experiment rather than a new required process for every task.

For a small set of representative tasks:

1. Select tasks with different levels of difficulty, such as a straightforward documentation task, a normal implementation task, and a difficult data-processing or integration task.
2. Run the same task with two or more model strengths.
3. Use the same project state, instructions, fixtures, and budget for each model.
4. Run the normal acceptance tests.
5. Run a few unseen or varied inputs.
6. Re-run the original tests to check for regressions.
7. Record attempts, duration, model usage, failures, recovery, and review effort.
8. Compare the total practical cost with the quality of the final result.
9. Preserve any useful fixtures, lessons, or failure cases.

The experiment should answer questions such as:

- Which tasks can the smaller model complete reliably?
- Which tasks benefit enough from a stronger model to justify its cost?
- Can a smaller model complete the task when given better context or a useful stub?
- Does a stronger model reduce total work by recovering more effectively?
- Which early signals indicate that a task should be escalated?
- Can the supervisor make a good model-selection decision before wasting substantial time?

## What Frameworks should not add yet

The article also discusses ideas that would be excessive for the current Frameworks project, including:

- A public leaderboard
- Hundreds of continuously refreshed benchmark tasks
- Robotics-style simulations
- A general program-size score
- A separate research-grade evaluation platform
- Running every task through multiple generations of agents
- A large public library of live benchmark challenges

Those ideas may make sense for comparing frontier models or building a public research benchmark. They would add substantial complexity without helping Frameworks' immediate goals.

## Recommended direction

Add a lightweight adaptive task evaluation pattern to Frameworks as a future experiment and use it first in milestone review for high-risk or data-processing features.

It should not be required for every small documentation change or straightforward code task. The amount of evaluation should be proportional to the risk, complexity, and likelihood that a solution could be overfit.

The central question should be:

> Can this model solve the task, adapt to reasonable new conditions, and preserve what already worked within an acceptable cost?

This methodology would strengthen Frameworks' ability to assign work economically while protecting its primary goals of security, performance, reliability, and efficiency.

## Status

This document records a future evaluation experiment and methodology. It does not add an implementation requirement or a test requirement at this time.
