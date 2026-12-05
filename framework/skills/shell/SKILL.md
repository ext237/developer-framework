---
name: shell
description: Standards for POSIX sh, Bash, and Zsh scripts - interpreter choice, quoting, errors, files, temporary data, security, ShellCheck and shfmt, and Bats tests. Use when writing, changing, reviewing, or testing a .sh file, a Bash or Zsh script, a shell function, or shell commands in CI or a Makefile.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Shell scripts

These rules apply to POSIX `sh`, Bash, and Zsh scripts. The `cli` skill applies to each script that people or other programs run: help, output, exit codes, and dry runs.

## Always apply

1. Choose one shell for each script, and set it in the first line: `#!/bin/sh`, `#!/usr/bin/env bash`, or `#!/usr/bin/env zsh`.
2. Do not use Bash or Zsh syntax in a `#!/bin/sh` script.
3. Start a Bash script with `set -euo pipefail`. Start a POSIX script with `set -eu`.
4. Quote each variable: `"$file"`, `"${items[@]}"`. Leave a variable unquoted only when you want word splitting, and say why in a comment.
5. Build command arguments in an array, not in a string. Never use `eval` with input.
6. Do not parse `ls` output. Use globs, or `find -print0` with `read -d ''` or `xargs -0`.
7. Read lines with `while IFS= read -r line`.
8. Create temporary files and folders with `mktemp`. Remove them with `trap ... EXIT`.
9. Never pipe a download into a shell: `curl ... | sh`.
10. Run ShellCheck and `shfmt -d -i 4 -ci -bn` before you hand in a change. Fix each finding, or disable one finding with a reason.
11. Move a script to a full language, such as Python, when it needs data structures or real error handling. Also move it when it is longer than about 150 lines.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Errors, functions, arguments, files, loops, portability between sh, Bash, Zsh, and macOS | [references/scripting.md](references/scripting.md) |
| Input, paths, secrets, permissions, downloads, local services | [references/security.md](references/security.md) |
| Names, formatting, file layout | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a script | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools and files

- [tools.json](tools.json): ShellCheck, shfmt, and Bats.
- [assets/script-template.sh](assets/script-template.sh): a Bash script with strict mode, help, argument parsing, cleanup, and a `main` function. Copy it for a new script.
