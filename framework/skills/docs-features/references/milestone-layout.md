# Milestone document layout

This document records the layout and milestone test rule for projects that use the framework.

## Hierarchy

A project has numbered milestones. A milestone groups the features that deliver that stage of the project. The project spec lists the milestones and identifies the features in each one.

Each milestone has a numbered folder. Its feature folders are inside it. Each feature contains its own task map and task files. A subtask is part of a task and stays under that feature. When a task is split into parts, keep the parts in the parent task file, as the task tier rules specify.

```text
docs/
    README.md
    project/
        PROJECT.md
    milestones/
        milestone-1/
            PROJ-001-short-name/
                PROJ-001-FEATURE.md
                PROJ-001-QA.md
                PROJ-001-SEC.md
                PROJ-001-TASKS.md
                tasks/
                    PROJ-001-T01-first-step.md
                    PROJ-001-T02-second-step.md
            PROJ-002-short-name/
                PROJ-002-FEATURE.md
                PROJ-002-TASKS.md
                tasks/
                    PROJ-002-T01-first-step.md
        milestone-2/
            PROJ-003-short-name/
                PROJ-003-FEATURE.md
                PROJ-003-TASKS.md
                tasks/
                    PROJ-003-T01-first-step.md
```

Use the existing feature and task IDs. A milestone folder groups features; it does not replace their IDs. The project spec and document index must link to the feature's actual folder and identify its milestone.

## Milestone tests

Run tests when the owner requests them. Do not run tests after every edit.

At the end of each milestone, run the required milestone tests and resolve failures before work starts on the next milestone. Record the results. A request for tests during a milestone does not replace the required end-of-milestone tests.


## Milestone review

At the end of each milestone, review the affected feature paths before acceptance.
Start after implementation and required focused tests exist.
Use one review window and one traversal when the same paths overlap.
Keep feature acceptance, code review, and security review as separate checklists.

### Review sequence

1. Complete the implementation and required focused tests.
2. Run the milestone build and test checks.
3. Review the affected feature paths with all three checklists.
4. Record findings under the checklist that found each finding.
5. Re-run relevant tests and check changed paths again.
6. Accept the milestone only after required findings are fixed or dispositioned.

A broader review is needed only when the affected paths or findings show a wider problem.

### Feature-acceptance checklist

For each important requirement:

- Identify the code path that implements the requirement.
- Confirm that the code follows the requirement.
- Check control-flow order when one rule can bypass another.
- Confirm that required helpers or safeguards are used.
- Check missing, empty, invalid, and boundary states.
- Identify behavior that the requirement did not request.
- Link the requirement to a test or other evidence.
- Compare test assertions with the approved requirement.
- Flag each unstated tolerance or shortcut for correction.
- Use the requirement-change process for an approved tolerance.

Passing tests do not prove compliance when the tests and code share a weakened assumption.

### Code-review checklist

During the same inspection, check:

- Correctness and maintainability.
- Error handling.
- Data flow and contracts.
- Unused or duplicated code.
- Integration with surrounding components.
- Build, lint, and test evidence.

### Security-review checklist

Security remains a separate responsibility and checklist.
It may inspect the same paths during the same review window.
Do not treat feature acceptance or code review as security evidence.

Check:

- Authentication and authorization.
- Input validation.
- Data exposure and privacy.
- Injection and unsafe execution.
- File, network, and process boundaries.
- Logging and secret handling.
- Concurrency or state issues with security consequences.

Record security evidence and each security finding separately.
