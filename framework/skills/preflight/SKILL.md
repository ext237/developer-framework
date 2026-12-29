---
name: preflight
description: Checks that the tools and the workspace are ready - at project setup, and before each work session, task, test run, or review. Reads each skill's tools.json, runs the check commands, reviews the security status of each tool, and asks the owner to install the missing ones. Also checks the Git branch, uncommitted changes, required paths, and file names. Use before setup, before development or testing work, and when a tool seems to be missing.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Preflight

**Goal:** work starts only when the tools and the workspace are ready, and the owner decides about each tool that is missing or not safe.

## Always apply

1. Run the preflight script before setup, and before each work session, task, test run, or review.
2. The script never installs anything. It reports what is ready and what is missing.
3. Install a tool only after the owner approves that tool. Give the owner choices: see [references/setup.md](references/setup.md).
4. Before you recommend a tool, write the dependency report with the `dependencies` skill. The report gives the current stable version and the security status. Do this also for installed tools.
5. A missing required tool stops the work that needs it. Continue the work that does not need it.
6. A check that did not run is "not checked". Never report it as ready or passed.
7. When a "When" condition does not apply to the project, the tool is not needed. Say so in the report.
8. A tool marked `OTHER SYSTEM` is for another operating system. Tell the owner which system needs it.
9. Record the commands that you ran, and the results.
10. Also run it while you plan a feature, before the first handoff. Tell the owner about each missing tool then, in the approval sweep. Then the build run does not stop in the middle. The `team-workflow` skill's `references/coordinator.md` has the steps.

## Sandbox readiness

Normal preflight confirms that required tools exist and that the workspace checks pass. It does not prove that a compiler, build system, package manager, or test runner can write its caches and temporary files inside a particular agent worktree or sandbox.

Before a long parallel or outside-agent task, run one representative build and one representative test inside the exact worktree and sandbox that will be used. Record the commands, results, writable cache and temporary paths, and any repair. Stop the task when either probe fails. Redirect paths into approved agent-specific locations before considering any exception to tool isolation. Reuse the result only while the agent, worktree, toolchain, sandbox, and relevant environment remain unchanged.

## Run it

```sh
# Project setup: all tools, for the security review.
python3 -I .agents/skills/preflight/scripts/preflight.py . --skills .agents/skills --setup

# Before work: tools, branch, uncommitted changes, file names, required paths.
python3 -I .agents/skills/preflight/scripts/preflight.py . --skills .agents/skills --branch main --require-path docs/README.md
```

Use `--json` for output that an agent reads. The script needs Python 3.10 or later, and nothing else.

| Exit | Meaning |
| --- | --- |
| 0 | Ready |
| 1 | A required tool is missing, or a workspace check failed |
| 2 | Wrong arguments, or no `tools.json` found |

## What it checks in a project

The script checks only the tools of the skills in `--skills`. Setup puts only the project's skills there.
Add tools that no skill names, such as a project build tool, to `.agents/tools.json`. Use the format in `framework/skill-format.md`.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Project setup: the security review, and how to ask the owner | [references/setup.md](references/setup.md) |
| Before work: what each workspace check means, and what to do | [references/session.md](references/session.md) |
