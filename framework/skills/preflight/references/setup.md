# Setup preflight

**Goal:** the owner installs only the tools that the project needs, and only tools that are safe now.

## Steps

1. Run the script with `--setup`. It lists each tool of the selected skills, installed or missing.
2. Remove the tools whose "When" condition does not apply to the project. Say which, and why.
3. Write the dependency report for the remaining tools. Use the `dependencies` skill's `references/report.md`.
4. Tell the owner about each tool that is not safe or not current, installed or missing. Recommend an update or a replacement.
5. Ask the owner about the missing tools that are RECOMMENDED. Use one message, in the format below.
6. Run the script again after the owner installs tools. Record the result.

## Sandbox readiness

Tool installation checks do not prove that an agent can build or test in its own sandbox. Before a long parallel or outside-agent task:

1. Use the exact agent worktree and sandbox.
2. Run one representative build and one representative test.
3. Confirm that compiler, build, package-manager, test-runner, cache, and temporary paths are writable in the approved scope.
4. Redirect caches and temporary files to separate approved paths when needed.
5. Re-run both probes after a repair.
6. Stop and report the setup failure if either probe still fails.

Do not disable a build tool's sandbox as the default repair. If that is necessary, obtain the owner's approval and record the reason and scope. Reuse a successful result only while the relevant environment is unchanged.

## Report and ask

Use the `dependencies` skill's `references/report.md` for the checks, the report format, and the owner's choices.
Check each tool against current sources.
For each installed tool, compare the installed version with the latest stable release.
Give the link to each tool's site, so the owner can read about it first.

## After the owner answers

1. Install only the tools that the owner approved. Run one install command at a time, and show its output.
2. Stop when an install fails. Show the error, and ask the owner what to do.
3. Run the preflight script again. Report the result.
4. Record the owner's answer for each tool. Do not ask again about a tool that the owner refused, unless a skill now requires it.
