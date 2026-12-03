# Settings tests and review checks

## Tests

1. Find each changed setting through the normal navigation, with the interface location in the register.
2. Test the default, a valid change, a value that is not valid, and a reset to the default.
3. Test that the value is kept after a reload, a new sign-in, and a restart.
4. Test allowed and denied reads and writes at the server or the API, not only in the interface.
5. Test that a user in one account cannot read or change a setting in another account.
6. Test precedence: a lower scope cannot change a value that a higher scope made required.
7. Test that no secret appears in a response, a log, or an error message.
8. Test start-up with a missing and a wrong configuration key. The product stops with a clear error.

## Review checks

- Each new or changed setting has a register entry in the same change.
- Each entry has an interface location that matches the labels in the interface.
- No field is empty. "None" is used where a field does not apply.
- The default is safe. A value that is not valid is rejected, not replaced.
- The server checks the permission for each read and write.
- No secret is in the register, the sample file, the code, or a log.
- A renamed key or a changed value format has a migration.
- The user guide, the administration guide, and `INSTALL.md` match the register.
