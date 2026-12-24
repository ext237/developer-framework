# Milestone document layout

This document records the target layout and milestone test rule for projects that use the framework. The current scripts and other instructions still use `docs/features/`. They must be updated before this layout is used for a project.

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
                    PROJ-001-T01.md
                    PROJ-001-T02.md
            PROJ-002-short-name/
                PROJ-002-FEATURE.md
                PROJ-002-TASKS.md
                tasks/
                    PROJ-002-T01.md
        milestone-2/
            PROJ-003-short-name/
                PROJ-003-FEATURE.md
                PROJ-003-TASKS.md
                tasks/
                    PROJ-003-T01.md
```

Use the existing feature and task IDs. A milestone folder groups features; it does not replace their IDs. The project spec and document index must link to the feature's actual folder and identify its milestone.

## Milestone tests

Run tests when the owner requests them. Do not run tests after every edit.

At the end of each milestone, run the required milestone tests and resolve failures before work starts on the next milestone. Record the results. A request for tests during a milestone does not replace the required end-of-milestone tests.

## Transition

The current feature and task checkers, paths, templates, and agent instructions must be updated together to support this hierarchy and the milestone test rule. Existing projects need a migration that preserves their documents, IDs, and links. Until that work is complete, the existing `docs/features/` layout remains the supported layout.
