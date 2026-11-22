# Logging, Diagnostics, and Audit Standard

**Scope:** Application logs, security events, business audits, and test records.

## Record types

- **Application log:** Diagnostic information about execution and errors.
- **Security event:** A protected record of a security-related action or failure.
- **Business audit:** A durable record of an approved business change.

A diagnostic message cannot replace a required business audit record.

## Severity levels

| Level | Purpose |
| --- | --- |
| DEBUG | Detailed safe information for controlled troubleshooting. |
| INFO | An important normal system event. |
| NOTICE | A notable expected condition. |
| WARNING | An unexpected condition that permits continued work. |
| ERROR | An operation that failed. |
| CRITICAL | A severe service or integrity failure. |
| ALERT | A condition that needs immediate response. |
| EMERGENCY | A severe incident that needs immediate response. |

Use a standard logger when one is available.
Use PSR-3 levels in a PHP application.

## Structured fields

1. Record the event time and severity.
2. Record a stable event name and component name.
3. Record a safe request or correlation ID.
4. Record a safe error code when an operation fails.
5. Include an operation ID or duration only when useful.
6. Keep log messages short and suitable for a search.

## Access and privacy

1. Do not log passwords, tokens, keys, cookies, or recovery codes.
2. Do not log protected field contents or complete request bodies.
3. Use approved fields and tested redaction for diagnostic context.
4. Limit access to application and security logs.
5. Keep logs outside public web paths.
6. Keep DEBUG logging off by default in production.
7. Set retention according to approved project requirements.
8. Document the actual configured log location and viewer.
9. Do not assume that an application uses the logger's default file path.

## Verification

1. Create a safe test error with a known correlation ID.
2. Confirm that the log contains a useful error code.
3. Confirm that the log does not contain test credentials or protected sentinel values.
4. Confirm that the production configuration does not enable DEBUG by default.
5. Record the tested commit and the observed results.

A log message does not prove that a database transaction completed.

## Log storage and file naming

1. Select the destination from the active platform and deployment model.
2. Use stdout or stderr with a log collector for managed server processes.
3. Use Laravel's `storage/logs/` only for file-based Laravel log channels.
4. Use an OS-managed destination for Apple, Windows, and local CLI applications.
5. Use a private state directory for files that require local persistence.
6. Do not put logs in the web root, source directories, or tracked project files.
7. Use a stable service identifier with the native log facility when supported.
8. Define retention, rotation, access rules, and redaction for each file destination.
9. Do not create a directory for runtime logs when a native log service is available.
10. For local Unix user tools, use the applicable XDG state directory.
11. Create a private log directory only if a file-based destination is required.
12. Keep real runtime logs out of version control and published source files.
