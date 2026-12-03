# Shell scripting

## Errors

1. `set -e` stops the script when a command fails. It does not apply inside `if`, `&&`, `||`, or some command substitutions. Check those results yourself.
2. `set -u` stops on an unset variable. Use `"${name:-}"` when a variable can be unset.
3. `set -o pipefail` makes a pipeline fail when any part fails. It is in Bash, Zsh, and POSIX sh since the 2024 standard. Check your target `sh` before you use it.
4. Print errors to standard error: `printf 'Error: %s\n' "$message" >&2`.
5. Exit with a non-zero code after an error. Follow the `cli` skill's exit codes.

## Functions

1. Put the script's steps in functions, and call `main "$@"` at the end.
2. Declare function variables with `local` in Bash and Zsh.
3. Return a status with `return`. Print a result with `printf`, and capture it with `$(...)`.
4. Write one comment line above each function: what it does, its arguments, and what it changes.

## Arguments and loops

1. Parse options with `getopts` for short options, or a `while`/`case` loop for long options.
2. Put file arguments after `--`: `rm -- "$file"`. A file name that starts with `-` is then not an option.
3. Use `printf`, not `echo`, for data. `echo` treats `-n` and backslashes differently in each shell.
4. Use `[[ ... ]]` in Bash and Zsh. Use `[ ... ]` in POSIX sh, and quote both sides.
5. Use `$(...)`, not backticks.

## Files

1. Create temporary data with `tmp_dir="$(mktemp -d)"`, and remove it in a `cleanup` function with `trap cleanup EXIT`.
   Make `tmp_dir` a global variable. The EXIT trap runs after a function returns, when its `local` variables are gone.
2. Check that a path is not empty before `rm -rf`: `rm -rf -- "${target:?}"`.
3. Write to a temporary file, then `mv` it over the target.
4. Set `umask 077` before you write a file that holds secrets.

## Portability

| Topic | macOS | Linux |
| --- | --- | --- |
| `/bin/bash` | Version 3.2. Use `#!/usr/bin/env bash` for a newer Homebrew Bash. | Version 5 |
| Default login shell | Zsh | Usually Bash |
| `sed -i` | Needs `-i ''` | Needs `-i` |
| `date`, `stat`, `readlink -f` | BSD options | GNU options |

1. Record the shells and systems that each script supports.
2. Test on each one. Use portable options, or check the system with `uname`.

## Performance

1. Do not start a new process in a loop when one command can do the whole list.
2. Use shell parameter expansion before `sed`, `awk`, or `cut` for small text changes.
3. Do not poll in a tight loop. Use `sleep` between checks.
