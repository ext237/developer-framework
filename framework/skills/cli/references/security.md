# Command security

1. Treat arguments, environment values, files, and messages as untrusted. Validate them.
2. Verify the identity of the user or service before the command reads or changes protected data.
3. Check permission for each operation and record. A local login or a shell account is not permission to change server records.
4. Do not accept a role or a user name from an argument as proof of identity.
5. Read secrets from the environment, a secret store, or a file with mode `0600`. Do not accept a secret as an argument: other users can see process arguments.
6. Never print secrets in output, logs, errors, or `--verbose` mode.
7. Bind a local HTTP or TCP listener to `127.0.0.1`. Check the `Host` header of HTTP requests.
8. Run external programs with an argument list, never through a shell string with input.
9. Ask the project owner before you add a plugin, a package, or an external program.

## Security review checks

- Each argument and input file is validated before use.
- Protected operations verify identity and check permission for each record.
- No secret is an argument, and no secret appears in output or logs.
- External programs run with argument lists.
- Local listeners bind to `127.0.0.1` and check `Host`.
