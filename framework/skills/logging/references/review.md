# Logging review checks

Each check matches a rule in `SKILL.md` or in [monitoring.md](monitoring.md).

## By reading the code

- Each log line has a level, an event name, and the component. The levels have one meaning in the project.
- Each request has an ID in its log lines, and in the error that the user sees.
- Each error is logged once, where the code handles it.
- No log line contains a password, a token, a key, a cookie, a recovery code, or a full request body.
- No log line contains personal data or protected fields. Record IDs are used instead.
- No error is caught, logged, and ignored.
- A required audit record is stored as a record, not only as a log line.
- Debug logging is off in the production settings.
- Logs are not in the web root, the source folders, or Git.
- The public health endpoint returns only "ok" or "not ok". It does not write data.

## By testing

1. Cause a test error with a known request ID. Find the log line by the ID. Check that it has a useful error code.
2. Sign in with a test password and a marker value in a protected field. Search the logs for both. Neither must appear.
3. Stop a service that the product uses. Check that the health check reports "not ok", and that the alert reaches its owner.
