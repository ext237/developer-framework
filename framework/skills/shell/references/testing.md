# Shell testing

The `cli` skill's `references/testing.md` applies. This file adds the shell rules.

1. Write tests with Bats. Put them in `tests/`, named `<script>.bats`.
2. Run each test in a temporary folder: `BATS_TEST_TMPDIR`. Never run a destructive test in the project folder.
3. Test file names with spaces, newlines, a leading dash, and non-ASCII characters.
4. Test a missing program, a read-only target, and a full or missing folder.
5. Test with each supported shell and system, such as macOS Bash 3.2 and Linux Bash 5.
6. Run `bash -n`, `sh -n`, or `zsh -n` to check the syntax.
7. Run ShellCheck and shfmt with the tests.
8. Record the shells, the commands, the results, and the tested commit.
