# Errors and logging

## Errors

1. Use typed domain exceptions for expected failures, named for the failure: `InvoiceNotFoundException`.
2. Let unexpected failures reach one central handler that returns a safe response.
3. Show users a safe message. Never show stack traces, SQL, secrets, or file paths.
4. Document expected exceptions a caller must handle with `@throws`.
5. Do not catch an exception only to ignore it. Handle it, add context and rethrow, or let it propagate.
6. Turn display of errors off in production; log them instead.

## Logging

1. Use a PSR-3 logger when the project or framework provides one. Framework skills name the alternative when it does not.
2. Use PSR-3 levels with their standard meaning: EMERGENCY, ALERT, CRITICAL, ERROR, WARNING, NOTICE, INFO, DEBUG.
3. Log structured context and a correlation ID, not interpolated strings.
4. Do not log credentials, tokens, encryption keys, personal data, or full request bodies.
5. Write logs to the configured collector or a private path. Never write logs inside the web root.
6. Do not add a second, incompatible logging vocabulary.

Reference: [PSR-3](https://www.php-fig.org/psr/psr-3/)
