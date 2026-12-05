# Security

**Goal:** the plug-in keeps the user's photos, metadata, and accounts safe.

## Network

1. Use HTTPS for each `LrHttp` request. Never send a password or a token over `http`.
2. Check the status in the response headers before you use the body. Treat the body as untrusted.
3. Give a timeout for each request. The timeout applies to each step of the connection.
4. Read the HTTP status in `headers.status`. When the network fails, the body is `nil` and the error is in `headers.error`.
5. Set the `Content-Type` header for each request with a body. Otherwise Lightroom sends `text/plain`.
6. Get the user's consent before photos, metadata, locations, or names of people leave the computer. Tell the user which data goes to which service.
7. Remove GPS data and personal metadata from an upload unless the user selects to keep it.

## Passwords and tokens

1. Store passwords and tokens with `LrPasswords.store`, and read them with `LrPasswords.retrieve`.
2. Never store a password or a token in `LrPrefs`, in a file, or in the code. `LrPrefs` is not encrypted.
3. Prefer OAuth tokens with the smallest scope to passwords.
4. When the user signs out, clear the stored token: store an empty string with `LrPasswords.store`. `LrPasswords` has no delete function.
5. Never write a password, a token, or a full request with headers to the log.

## Commands

1. Use `LrTasks.execute` only when no SDK API does the task. To open a file in an application, use `LrShell.openFilesInApp`.
2. Escape each path and each value from a user or from photo metadata. Never put one in a command without escape.
3. On macOS, put each value in single quotes. Change each `'` in the value to `'"'"'`.
4. On Windows, put each value in double quotes. Then put the full command in a second pair of double quotes.
5. Do not put a value that has a double quote or a `%` in a Windows command. `cmd.exe` expands `%NAME%` also in quotes. Show an error, or give the value in a temporary file.
6. Check the exit code. Show an error when the command fails.
7. `LrTasks.execute` returns only the exit code. To read the output, send it to a temporary file, and read the file.
8. The Mac App Store version of Lightroom Classic can block helper programs. Test that version when users can have it.
9. Sign each helper program that the plug-in includes. Notarize the macOS programs.

## Files

1. Use `LrPathUtils` and `LrFileUtils` for each path and file.
2. Write only to the folder that the user selected, or to `LrPathUtils.getStandardFilePath("temp")`.
3. Never delete or overwrite a photo or a file that the plug-in did not create.
4. Check each file name from a server or from metadata. Do not let the path leave the target folder.

## Security review checks

- Each `LrHttp` request uses HTTPS, has a timeout, and checks the response status.
- Photos and metadata leave the computer only after the user's consent. GPS data is removed unless the user keeps it.
- Each `LrHttp` request reads `headers.status`, handles a `nil` body, and sets `Content-Type`.
- Passwords and tokens are in `LrPasswords`. None are in `LrPrefs`, a file, the code, or the log.
- Each `LrTasks.execute` call is necessary, escapes each value for the platform, and checks the exit code.
- Each included helper program is signed. The macOS programs are notarized.
- The plug-in writes only to folders that the user selected or to the temporary folder. It deletes only its own files.
