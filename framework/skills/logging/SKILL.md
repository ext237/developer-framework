---
name: logging
description: Logging, audit records, health checks, and monitoring - log levels, structured log fields, request IDs, what never goes in a log, where logs are stored, health check endpoints, alerts, and the cost of monitoring. Use when writing or reviewing code that handles errors, records security events or business changes, adds a log line, or adds monitoring or a health check.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Logging

**Goal:** an operator can find out what went wrong from the logs, and the logs never expose a secret or a person's data.

## Three kinds of record

| Record | Purpose | Example |
| --- | --- | --- |
| Application log | Find and fix errors | "Payment call timed out after 10 s" |
| Security event | Show who tried to do what, and if it worked | "Sign-in failed for account 4821" |
| Audit record | A lasting record of a business change | "Order 1077 refunded by user 12" |

A log line is not an audit record. When a requirement needs an audit record, store it in the database or the audit service, not only in the log.

## Always apply

1. Use the platform's log levels: debug, info, warning, error. Use one meaning for each level in the whole project.
2. Give each log line the time, the level, a stable event name, and the component.
3. Give each request an ID, and put it in each log line of that request. Show the same ID in the error that the user sees.
4. Log an error once, where the code handles it, with what the code tried to do. Do not log it again at each level.
5. Never log a password, a token, a key, a cookie, a recovery code, or a full request body.
6. Do not log personal data or protected fields. Log the record ID instead.
7. Do not catch an error, log it, and continue as if nothing happened. The `defects` skill covers this.
8. Debug logging is off in production by default.
9. Keep logs out of the web root, the source folders, and Git.
10. Use the platform's log destination, such as standard output for a server process, or the platform's log file for WordPress.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Health checks, metrics, alerts, monitoring cost | [references/monitoring.md](references/monitoring.md) |
| Reviewing logging and monitoring | [references/review.md](references/review.md) |
