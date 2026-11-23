# CLI and Background Job Standard

**Use when:** The project contains command-line tools, maintenance scripts, or scheduled jobs.

Read the matching language guide for each command implementation.
Use `shell.md` for Bash, Zsh, or POSIX shell.
Use `powershell.md` for PowerShell.
Use `swift.md` or `csharp-dotnet.md` for compiled commands written in those languages.

## Command contract

1. Give each command one defined purpose and a descriptive name.
2. Document its arguments, environment needs, exit codes, and effects.
3. Set explicit defaults for optional arguments.
4. Validate each argument before a destructive operation begins.
5. Provide `--help` with the approved parameter names and usage examples.
6. Use `--dry-run` when a safe, side-effect-free preview is practical.
7. Define behavior for missing configuration, unknown arguments, and invalid paths.
8. Avoid interactive prompts in unattended mode unless the command explicitly requires interaction.
9. Do not silently turn an error into a successful exit code.

## Output and status

1. Write machine-readable result data to standard output when the contract requires it.
2. Write human diagnostics and failures to standard error.
3. Keep machine-readable output free of banners and progress text.
4. Use one documented, stable output schema when another tool consumes the result.
5. Use exit code zero only for the defined success condition.
6. Define nonzero codes for different failure classes when callers need them.
7. Never print credentials, access tokens, private records, or protected environment values.
8. Use a correlation ID for a long-running job when log tracing is necessary.

## Files and destructive work

1. Show the target path or record group before a destructive operation when safe.
2. Verify that a target path is within the allowed working directory.
3. Reject unexpected symbolic links or unsafe path traversal when applicable.
4. Write a temporary file before replacing a required durable file.
5. Use atomic replacement where the storage platform supports it.
6. Define recovery for a partial write or interrupted batch.
7. Require an approved confirmation flag for irreversible commands.
8. Never use a preview mode that performs hidden writes or network side effects.

## Jobs, retries, and interruption

1. Give each recurring job a stable job identifier.
2. Define timeout, retry count, backoff, and failure reporting.
3. Use an idempotency key when repeated execution can duplicate work.
4. Keep work bounded by an approved batch size or runtime limit.
5. Prevent concurrent execution when shared state requires serialization.
6. Recheck credentials and permissions when delayed execution changes authorization.
7. Release locks and temporary resources on expected cancellation.
8. Record safe progress checkpoints for resumable operations.
9. Do not claim recovery succeeded without inspecting durable state.

## Human and agent use

1. Write one command per procedural step in the operator guide.
2. State the expected result and failure signal for each step.
3. Avoid ambiguous confirmations such as `OK` when a more specific response is possible.
4. Provide noninteractive usage for automated agents when practical.
5. Keep command options stable or document a migration path.
6. Make errors actionable without exposing secrets or internal system details.

## Tests and review

1. Test valid, invalid, missing, and conflicting arguments.
2. Test normal exit, failure exit, interruption, and cleanup.
3. Test standard output and standard error independently.
4. Test machine output against the declared schema.
5. Test dry-run mode for forbidden side effects.
6. Test duplicate execution and retry behavior when applicable.
7. Test path permissions, unwritable output, and malformed files.
8. Run commands only in an approved disposable environment during destructive tests.
9. Record the command, environment, tested commit, and observed outcome.

## Internal tool authorization

1. Use approved identity verification for commands that access protected resources.
2. Check operation, record, and field permissions before reading or changing protected data.
3. Treat command arguments, files, environment values, and messages as untrusted.
4. Reject an actor or role claim that the caller supplies without trusted verification.
5. Require human approval for new command plugins and external tools.
6. Bind any local HTTP or TCP management endpoint to `127.0.0.1`.
7. Validate Host authority when a command exposes an HTTP listener.
8. Test a denied actor and a malformed request before accepting the tool.

## Command and job performance review

1. Bound memory, retries, concurrency, and work done per batch.
2. Stream large files and large query results when full loading is unnecessary.
3. Avoid repeated process creation and network calls inside loops.
4. Measure elapsed time, memory, I/O, and throughput for affected jobs.
5. Verify interruption, progress, and restart behavior under realistic loads.
6. Record the result in the required performance impact assessment.

## Source structure check

Run `python3 standards/shared/tools/check_code_structure.py <changed-source-paths>` after code changes.
Use the matching language analyzer and record the result.
A missing parser or manual check is NOT VERIFIED, not PASS.
Refactor oversized functions or components before accepting the change.

## Identifier naming and code formatting

### Platform and toolchain rules

- Preserve documented command names, switches, exit codes, and environment variable names.
- Keep interpreter-specific command entry points and case behavior compatible with supported systems.

### Project conventions

- Use lowercase kebab-case for public commands and long options when the platform supports them.
- Name flags by their enabled behavior, such as `--dry-run` or `--include-archived`.
- Use short flags only for common, unambiguous operations and keep them stable.
- Use `UPPER_SNAKE_CASE` for environment variables, with a product prefix when collision risk exists.
- Do not make shell scripts, Python commands, and PowerShell cmdlets share one generic naming pattern.
- Use the selected implementation language indentation and formatter configuration.

- Preserve literal tab indentation for Makefile recipe lines when the project uses Make.
### Verification

Run CLI help or snapshot tests and the native formatter for the implementation language.

**Reference:** https://www.gnu.org/prep/standards/html_node/Command_002dLine-Interfaces.html

## File names and file placement

### Platform and toolchain rules

- The operating system and package manager control how published entry points are invoked.
- Use the interpreter, entry-point metadata, or executable format required by the selected runtime.
- Keep the approved command name stable because users and scripts may depend on it.
- Use the native operating system locations for writable user or service state.

### Project conventions

- Place published wrapper commands in `bin/` only when the runtime uses that layout.
- Place development and maintenance commands in `scripts/`.
- Use lowercase kebab-case for portable command names when supported.
- Keep business logic in the language's approved source owner.
- Keep command tests in `tests/` and safe fixtures under that owner.
- Store non-secret default settings with the selected package or app configuration.
- Keep persistent logs outside the install directory and source tree.
- Use XDG state and cache locations on Linux when applicable.
- Use the app's support or cache directory on macOS when applicable.
- Use the approved application-data directory on Windows.
- Put generated reports in the user-selected output location.
- Do not publish duplicate commands from `bin/`, `scripts/`, and source files.
