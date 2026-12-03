# Shell security

The `cli` skill's `references/security.md` applies. This file adds the shell rules.

1. Quote each expansion. An unquoted value with spaces or `*` becomes more than one argument.
2. Never pass input to `eval`, `sh -c`, `bash -c`, or `source`.
3. Pass input to other programs as separate arguments, after `--`.
4. Check each path before you delete, move, or overwrite: it is not empty, and it is inside the allowed folder.
5. Reject symbolic links when a protected operation must stay in one folder: `[ -L "$path" ]`.
6. Do not put a secret in a command argument. Other users can see process arguments with `ps`.
7. Do not print secrets. Turn off `set -x` around commands that use them.
8. Read secrets from the environment, a secret store, or a file with mode `0600`.
9. Download a file, check its checksum or signature, then run it. Never `curl ... | sh`.
10. Bind a local server to `127.0.0.1`.
11. Ask the project owner before the script depends on a new external program.

## Security review checks

- Each expansion is quoted, or has a comment that explains why not.
- No input reaches `eval`, `sh -c`, or `source`.
- Delete and overwrite paths are checked for empty values and allowed folders.
- No secret is in an argument, in `set -x` output, or in a log.
- Downloads are checked before they run.
- Temporary files are created with `mktemp` and removed by a trap.
