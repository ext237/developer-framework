# PowerShell security

The `cli` skill's `references/security.md` applies. This file adds the PowerShell rules.

1. Validate each parameter with types and validation attributes.
2. Never pass input to `Invoke-Expression`, `[scriptblock]::Create()`, or `Add-Type` with source code.
3. Call native programs with arguments as separate values: `& $tool --name $value`. Do not build one command string.
4. Use `-LiteralPath` for paths from input. Check that each path is inside the allowed folder.
5. Accept credentials as `[pscredential]`. Read stored secrets with the SecretManagement module. Never write a secret in plain text.
6. Do not write secrets in verbose, debug, or transcript output.
7. Do not change the execution policy to bypass a signing check. Sign scripts when the organization requires it.
8. Check the user's permission before each protected operation. A Windows login is not permission to change server records.
9. Use JEA (Just Enough Administration) or constrained endpoints for remoting that gives limited rights.
10. Bind a local HTTP listener to `127.0.0.1`, and check the `Host` header.
11. Install modules only from a trusted repository, at a fixed version, after approval.

## Security review checks

- No input reaches `Invoke-Expression`, a created script block, or `Add-Type`.
- Native programs get separate arguments.
- Paths from input use `-LiteralPath` and are checked against the allowed folder.
- Secrets are `[pscredential]` or SecretManagement values, and never appear in output or transcripts.
- The execution policy is not bypassed.
- New modules are approved and pinned to a version.
