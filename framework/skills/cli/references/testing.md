# Command testing

1. Test valid, invalid, missing, and conflicting arguments.
2. Test each exit code.
3. Test standard output and standard error apart. Machine output contains no messages.
4. Test `--json` output against its schema.
5. Test that `--dry-run` changes nothing: compare the files and records before and after.
6. Test interruption: send `SIGINT` during work. Temporary files and locks are gone.
7. Test a second run of the same job. It does not repeat the effect.
8. Test paths with spaces, non-ASCII characters, and a missing or read-only target.
9. Test without a terminal. The command does not wait for a prompt.
10. Run destructive tests only in a temporary folder or a disposable environment.
11. Compare the `--help` output with a saved copy, so changes are deliberate.
12. Record the command lines, the environment, the results, and the tested commit.
