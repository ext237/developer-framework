# Monitoring and health checks

**Goal:** the operator knows when the product fails, before users report it, and monitoring does not slow the product down.

Choose monitoring for the size of the product. A small site does not need a large monitoring system.

## Health checks

1. Give the deployment one health endpoint that returns "ok" or "not ok", and nothing more, to the public.
2. When the platform uses them, separate two checks: "the process runs" (liveness) and "the process can take requests" (readiness).
3. Put details, such as the state of the database, behind a sign-in for operators.
4. A health check does not write data, and does not run a slow query. Give each check a timeout.

## What to watch

Choose only the signals that the product needs:

- Errors: the number of failed requests and failed jobs.
- Speed: the time of the main actions, at the median and at p95.
- Queues: the number of waiting jobs.
- Resources: processor, memory, and disk.

1. Give each alert an owner, and the steps to take when it fires.
2. Set the limits from the project's targets. Do not invent a target for the owner.
3. Send each alert only to the people that the owner names.

## Cost

1. Limit the number of metrics and log lines. Do not use a user ID or a full URL as a metric label.
2. Keep detailed tracing off, or sample a small part of the requests.
3. Set how long each log and metric is kept, and delete it after that time.
4. When monitoring fails, the product continues to work. A required audit record is the exception: the action stops when the record cannot be saved.
5. Measure the cost of monitoring with the `performance` skill. Do not claim that it has no cost without a measurement.

## Documents

Write the health checks, the log location, the alerts, and the steps for each alert in the administration guide. The `docs-repository` skill covers it.
