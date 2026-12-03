# Windows app security

## Local trust

1. Treat local files, registry values, arguments, clipboard data, and protocol or file activations as untrusted.
2. Authenticate each local helper or service client before a protected operation. Check the caller's identity on a named pipe with the pipe's client process and token. Set a pipe security descriptor that allows only the expected users.
3. Authorize the actor, the operation, the record, and the fields in the helper again.
4. Do not trust a caller only because it is local or uses loopback.
5. Bind a local HTTP listener to `127.0.0.1`. Check the `Host` header and reject other origins.

## Elevation

1. Run as a standard user. Set `asInvoker` in the app manifest.
2. Put work that needs administrator rights in a separate, small, reviewed process or service. Start it only for that work.
3. Test each administrative action as a standard user. It must fail safely.
4. Limit registry, file system, process, service, and firewall changes to the reviewed scope.

## Loading code

1. Load DLLs only from the app folder or `System32`. Use `SetDefaultDllDirectories` with `LOAD_LIBRARY_SEARCH_DEFAULT_DIRS` in native code.
2. Do not load a DLL or plug-in from the current directory, a user folder, or a network share.
3. Start processes with the full executable path and a separate argument list. Do not use `cmd /c` with input.
4. Install the app in Program Files, or as an MSIX package. Standard users cannot change those folders.

## Secrets and data

1. Protect secrets with DPAPI (`ProtectedData` with `CurrentUser` scope) or Windows Credential Manager.
2. Use Windows Hello or the Web Authentication API for sign-in where the product supports it.
3. Store user data in `%LOCALAPPDATA%\<Product>` or the package's local folder. Do not store it in the install folder.
4. Do not write secrets to logs, crash dumps, or the event log.

## Platform protections

1. Do not turn off Windows Defender, SmartScreen, User Account Control, or Smart App Control to make an install work.
2. Keep the compiler protections on for native code: `/guard:cf`, `/DYNAMICBASE`, `/NXCOMPAT`, and `/CETCOMPAT`.

## Security review checks

- Input from files, the registry, arguments, IPC, and activations is validated.
- IPC callers are authenticated and authorized in the helper.
- The app runs as a standard user. Elevated work is in a separate reviewed process.
- DLLs load only from safe folders. Processes start with full paths and argument lists.
- Secrets use DPAPI or Credential Manager. No secret is in logs.
- Local HTTP listeners bind to `127.0.0.1` and check `Host`.
- No Windows protection is turned off.
