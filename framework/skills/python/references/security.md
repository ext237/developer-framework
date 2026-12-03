# Python security

## Input

1. Treat as untrusted: command arguments, environment values, files, request data, message payloads, and responses from other services.
2. Validate structure and values at the boundary with a schema library or explicit checks. Pydantic, attrs validators, and dataclass checks are common choices.
3. Reject unknown fields when the contract does not allow them.
4. Limit the size of input: file size, request body, list length, recursion depth, and run time.
5. Validate values separately from authorization decisions.

## Authorization

1. Derive the acting user from a verified session, token, or service credential. Never from a request field.
2. Authorize each operation, record, and writable field before reading or changing data.
3. Filter protected fields before returning or logging data.
4. Apply the same checks in internal tools, admin scripts, and background jobs.

## Dangerous functions

| Do not use | With | Use instead |
| --- | --- | --- |
| `eval()`, `exec()`, `compile()` | Any input | A parser or a lookup table |
| `pickle`, `shelve`, `marshal` | Data that a user or another system can change | JSON, or a validated schema |
| `yaml.load()` | Any file | `yaml.safe_load()` |
| `subprocess` with `shell=True`, `os.system()` | Any input | `subprocess.run([...], check=True)` with an argument list |
| `xml.etree`, `xml.dom.minidom` | XML from outside | `defusedxml` |
| `tarfile.extractall()`, `zipfile.extractall()` | Archives from outside | Check each member path, or use `filter="data"` on Python 3.12 and later |
| `random` | Tokens, passwords, keys | `secrets` |
| `tempfile.mktemp()` | Any file | `tempfile.NamedTemporaryFile()` or `mkstemp()` |

## Files and paths

1. Resolve a user-supplied path with `Path.resolve()`, then check that it is inside the allowed folder with `is_relative_to()`.
2. Reject symbolic links when the operation must stay inside one folder.
3. Write a temporary file in the same folder, then replace the target with `os.replace()`. The target stays valid if the program stops.
4. Create files that hold secrets with mode `0o600`.

## Secrets and logs

1. Read secrets from the environment or a secret store. Never put them in source files, logs, or exception messages.
2. Do not log request bodies, tokens, passwords, or personal data.
3. Use `logging` with structured fields. Do not use `print()` for diagnostics in a service.

## Local HTTP services

1. Bind a local development server to `127.0.0.1`, not `0.0.0.0`.
2. Set the allowed host names in the framework, such as Django `ALLOWED_HOSTS`. Reject other `Host` values.
3. Turn off debug mode outside development. A debug page shows code and settings.
4. Require authentication on internal and admin endpoints, also on `localhost`.

## Dependencies

1. Pin versions in the lock file. Install from the lock file in CI.
2. Run `pip-audit` in CI. A known vulnerability in a used package blocks the merge.
3. Ask the project owner before you add a package.

## Security review checks

- Each external value is validated before use, and each size has a limit.
- Each protected operation checks the acting user and the record.
- No dangerous function from the table above takes input from outside.
- SQL uses parameter binding or the query layer.
- Paths from outside are resolved and checked against the allowed folder.
- No secret appears in source, logs, errors, or test fixtures.
- Local servers bind to `127.0.0.1`, and debug mode is off outside development.
- `pip-audit` ran, and its result is recorded.
