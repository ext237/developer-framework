# Shell review checks

Run these with the checks in [security.md](security.md) and the `cli` skill's review checks.

- The first line names the right shell, and the script uses only that shell's syntax.
- Strict mode is set: `set -euo pipefail` in Bash, `set -eu` in POSIX sh.
- Steps are in functions, and the script ends with `main "$@"`.
- Command arguments are built in arrays, not strings.
- No `ls` parsing. Lines are read with `IFS= read -r`.
- `printf` is used for data. `$(...)` is used, not backticks.
- The script is short enough for a shell. A longer one has a reason, or moves to another language.
- ShellCheck and shfmt pass. Each disabled ShellCheck finding has a reason.
- Bats tests ran on each supported shell. The results are recorded.
