# Setup preflight

**Goal:** the owner installs only the tools that the project needs, and only tools that are safe now.

## Steps

1. Run the script with `--setup`. It lists each tool of the selected skills, installed or missing.
2. Remove the tools whose "When" condition does not apply to the project. Say which, and why.
3. Write the dependency report for the remaining tools. Use the `dependencies` skill's `references/report.md`.
4. Ask the owner about the missing tools that are RECOMMENDED. Use one message, in the format below.
5. Tell the owner about each tool that is not safe or not current, installed or missing. Recommend an update or a replacement.
6. Run the script again after the owner installs tools. Record the result.

## Report and ask

Use the `dependencies` skill's `references/report.md` for the checks, the report format, and the owner's choices.
Check each tool against current sources. A tool that was safe when the framework was written can be unsafe now.
For each installed tool, compare the installed version with the latest stable release.
Give the link to each tool's site, so the owner can read about it first.

## After the owner answers

1. Install only the tools that the owner approved. Run one install command at a time, and show its output.
2. Stop when an install fails. Show the error, and ask the owner what to do.
3. Run the preflight script again. Report the result.
4. Record the owner's answer for each tool. Do not ask again about a tool that the owner refused, unless a skill now requires it.
