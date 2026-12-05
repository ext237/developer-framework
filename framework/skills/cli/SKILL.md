---
name: cli
description: Standards for command-line tools, maintenance scripts, and scheduled or background jobs in any language - arguments, help, output, exit codes, dry runs, destructive work, retries, interruption, and testing. Use when designing, changing, reviewing, or testing a command, a script that people or agents run, or a recurring job.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Command-line tools and jobs

These rules describe how a command behaves. The language skill describes how to write it: `shell`, `powershell`, `python`, `javascript`, `php`, `csharp`, or `swift`.

## Always apply

1. Give each command one purpose and a name that says it. Use lowercase kebab-case, such as `sync-orders`.
2. Give each command `--help`, with each option, its default, and one example.
3. Validate each argument before the command changes anything.
4. Write results to standard output. Write messages, warnings, and errors to standard error.
5. Exit with 0 only for success. Exit with a non-zero code for each failure. Document the codes.
6. Give `--dry-run` to each command that changes data, when a preview is possible. A dry run changes nothing.
7. Ask for confirmation before irreversible work, or require a flag such as `--yes`. Never prompt when input is not a terminal.
8. Never print a secret, a token, or private data, also not in verbose or debug output.
9. Make each repeatable job safe to run twice.
10. Clean up temporary files and locks when the command stops, also after Ctrl+C.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Options, help text, output formats, exit codes, color, prompts | [references/interface.md](references/interface.md) |
| Deleting or replacing files, paths, dry runs, confirmations | [references/safety.md](references/safety.md) |
| Scheduled jobs, retries, locks, interruption, resuming | [references/jobs.md](references/jobs.md) |
| Identity, permissions, secrets, local listeners | [references/security.md](references/security.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a command | [references/review.md](references/review.md) and [references/security.md](references/security.md) |
