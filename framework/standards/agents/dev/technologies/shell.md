# POSIX Shell, Bash, and Zsh Standard

**Use when:** Work includes `.sh` files, Bash scripts, Zsh scripts, or Unix shell commands.

Read `cli.md` for command contracts, exit codes, safety, and background jobs.

## Interpreter and syntax

1. Choose POSIX `sh`, Bash, or Zsh for each script.
2. Give executable scripts an accurate interpreter line.
3. Do not use Bash-only syntax in a script declared as POSIX `sh`.
4. Document the supported macOS or Unix shell version when it matters.
5. Quote variable expansions used as file paths or arguments.
6. Use arrays for argument lists in Bash or Zsh when appropriate.
7. Do not store a command line in one string and run it through `eval`.
8. Avoid parsing `ls` output or splitting filenames on spaces.
9. Use `IFS= read -r` when processing lines that may contain backslashes.
10. Check command status where failure changes the required result.
11. Use Bash `pipefail` only when the selected shell supports it.

## Functions, effects, and permissions

1. Give each named function a clear purpose and documented effects.
2. Keep functions small and use descriptive names.
3. Declare which directories and programs the script may change.
4. Validate paths before deleting, overwriting, or moving files.
5. Reject unsafe symbolic links when a protected operation requires it.
6. Use a unique temporary directory and clean it on expected exit paths.
7. Use `trap` for cleanup when interruption can leave unsafe state.
8. Check user identity and authorization before protected commands.
9. Do not assume a local script inherits permission to change server records.
10. Never use `curl ... | sh` to install unreviewed dependencies.
11. Obtain human project manager approval before adding external commands.

## Data, output, and secrets

1. Separate result output from diagnostics when a machine consumes the result.
2. Return nonzero status when a required command fails.
3. Do not echo passwords, access tokens, or private environment values.
4. Use safe temporary files with restricted permissions for sensitive content.
5. Avoid command lines that reveal credentials through process inspection.
6. Do not pass untrusted data into shell evaluation or unsafe substitutions.
7. Keep retries bounded. Avoid tight polling loops that consume idle CPU.
8. Bind locally started network services explicitly to `127.0.0.1`.
9. Validate HTTP Host values when a script starts an HTTP service.

## Tests and performance

1. Run the selected shell syntax check, such as `bash -n` for Bash.
2. Use approved ShellCheck and shfmt configurations when installed.
3. Test paths with whitespace, newlines, and non-ASCII characters where relevant.
4. Test missing tools, denied permissions, partial writes, and interrupted runs.
5. Test dry-run commands for absence of side effects.
6. Run destructive tests only inside an approved disposable directory.
7. Check process counts, repeated subprocess creation, and I/O cost.
8. Measure elapsed time and memory for heavy scripts.
9. Record tool versions, exact command, tested commit, and actual results.
10. Run the shared performance impact assessment on every script change.
11. Run `standards/shared/tools/check_code_structure.py` and record Shell as NOT VERIFIED without an approved analyzer.
12. Require a manual review of long functions and nested conditionals.

## Official reference

[GNU Bash manual](https://www.gnu.org/software/bash/manual/)

## Identifier naming and code formatting

### Platform and toolchain rules

- Keep POSIX shell syntax separate from Bash or Zsh-only features when portability is required.
- Preserve exported environment variable names and command-line option names as contracts.
- Keep shell interpreter directives and required variable names valid for the selected shell.

### Project conventions

- Use `snake_case` for function names and local variables in shell scripts.
- Use `UPPER_SNAKE_CASE` for exported environment variables and fixed global values.
- Keep loop variables concise only when their scope and purpose are clear.
- Use two-space indentation and braces consistently for variable expansion.
- Quote variable expansions unless the command requires deliberate splitting or globbing.
- Do not use uppercase for ordinary mutable variables solely because the language permits it.

### Verification

Run the approved `shfmt -d -i 2` format check and ShellCheck, if installed and approved.

**Reference:** https://google.github.io/styleguide/shellguide.html

## File names and file placement

### Platform and toolchain rules

- Use the shell interpreter supported by the target operating system.
- Keep the shebang consistent with the script's actual syntax and interpreter.
- A published executable command does not require a `.sh` extension.
- Preserve filenames referenced by launch scripts, packages, or service configuration.
- Use native file permissions where scripts execute directly.

### Project conventions

- Place distributed command entry points in `bin/`.
- Name published commands in lowercase kebab-case, such as `sync-orders`.
- Put developer-only scripts in `scripts/`, such as `check-release.sh`.
- Put reusable sourced functions in one `lib/` owner when needed.
- Name sourced libraries in lowercase kebab-case, such as `log-output.sh`.
- Put shell tests and synthetic fixtures under `tests/`.
- Use secure OS temporary directories instead of writing temporary files in source.
- Keep secrets out of scripts and tracked configuration.
- Use XDG or service-managed locations for persistent state and logs on Unix.
- Do not add competing `shell/`, `bash/`, and `scripts/` owners.
