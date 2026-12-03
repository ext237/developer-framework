# Command review checks

Run these with the checks in [security.md](security.md) and the language skill's review checks.

- `--help` lists each option with its default and an example.
- Results go to standard output. Messages go to standard error.
- Exit codes are documented, and no error exits with 0.
- Each command that changes data has `--dry-run` or a documented reason why it cannot.
- Irreversible work asks for confirmation or `--yes`, and never prompts without a terminal.
- Paths are resolved and checked against the allowed folder.
- Files are replaced by a rename, not written in place.
- Jobs have a timeout, a retry limit, a lock, and a safe second run.
- Temporary files and locks are removed after an error or a signal.
- Option names are unchanged, or the old name still works with a warning.
