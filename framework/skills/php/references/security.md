# PHP security

Framework skills add the framework's own functions for these rules (for example WordPress nonces and `esc_html()`). The rules themselves do not change.

## Input

1. Treat as untrusted: superglobals, request bodies, headers, cookies, uploaded files, environment values, remote responses, and stored data at output.
2. Read only the named keys an operation needs. Do not loop over a whole superglobal.
3. Validate type, length, format, and range at the trust boundary. Validate closed value sets against an allowlist with strict comparison.
4. Pass an explicit filter to `filter_input()` and `filter_var()`. The default filter does not sanitize.
5. Validate values separately from authorization decisions.

## Authentication and authorization

1. Derive the acting user from trusted server context, never from a request field.
2. Authorize each requested operation, record, and writable field before reading or changing data.
3. Authorize protected reads before loading or returning data. Filter protected fields before rendering or serializing.
4. Reject added or changed form fields the actor cannot modify.
5. Verify a CSRF token on every state-changing request from a browser session. A token is not authorization.
6. Require the same authentication and authorization in internal tools and admin scripts.

## Output

1. Encode each value when you output it, for its context: HTML text, attribute, URL, JavaScript, JSON.
2. Use `json_encode()` with its default escaping, or the framework's JSON function. Do not disable escaping.
3. Do not use a sanitization function as an encoding function.

## Database

1. Use prepared statements with bound parameters, or the project's query layer.
2. Never place input in identifiers (table or column names) without an allowlist.
3. Create one placeholder per value for an `IN` list.

## Files, shell, and remote requests

1. Store uploads outside the web root, or in a location that cannot execute code. Check type by content, not by name.
2. Never build a file path from input without normalizing it and checking it stays inside the allowed directory.
3. Do not call `exec()`, `system()`, `shell_exec()`, or `proc_open()` with input. If a command is required, use a fixed command and `escapeshellarg()` for each argument.
4. Allowlist hosts for server-side requests to user-supplied URLs. Block internal addresses.
5. Redirect only to allowlisted or same-site URLs.

## Prohibited

1. `eval()`, `create_function()`, `extract()`, `goto`, backtick shell execution.
2. The `@` error suppression operator.
3. `unserialize()` on untrusted data.
4. Global PHP setting changes at runtime (`ini_set()`, `error_reporting()`, `date_default_timezone_set()`) in library or plugin code.
5. Credentials in source files.

## Local services

1. Validate the allowed `Host` header on PHP HTTP services.
2. Bind local development servers to `127.0.0.1`, never `0.0.0.0`.

## Security review checks

- Each external value is validated at the boundary.
- The actor comes from server context; each protected read and write is authorized.
- Each state-changing browser request verifies a CSRF token.
- Each query uses bound parameters.
- Each output is encoded for its context.
- No prohibited construct is present.
- Errors and logs expose no secrets, personal data, SQL, stack traces, or file paths.
- Tests cover a denied actor, a tampered form, and a direct record ID.
