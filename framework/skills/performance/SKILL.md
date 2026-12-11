---
name: performance
description: Performance of server code, data access, and background work - deciding if a change can affect speed or resources, measuring before and after, budgets, slow queries, large data, caching, timeouts, and safe retries. Use when writing or reviewing code that reads or writes data, handles requests, processes files or lists, calls services, or runs jobs, and when a test becomes slower. Page load speed is in the web-testing skill.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Performance

**Goal:** a change does not make the product slower or heavier without a measured reason and the owner's approval.

## Always apply

1. Before you change code, decide its impact: "No impact", "Measure", or "Not checked". Write it in the pull request, with the reason.
2. "No impact" needs a reason, such as "Changes only a label". A change to a loop, a query, a request, a file, or a job needs "Measure".
3. Measure before and after the change, with the same data and the same environment. See [references/measuring.md](references/measuring.md).
4. Never claim that a change is faster without a measurement. An estimate is not a measurement.
5. Correct and secure code comes first. Then accessible code, then speed, then short code.
6. Do not read a list or a table without a limit. Page or stream large results.
7. Do not run a query or a request inside a loop when one query can get all the rows.
8. Give each call to another service a timeout.
9. When a request can repeat, make it safe to repeat: the second request must not do the work again.
10. When a measurement does not run, the impact is "Not checked". It is not "No impact".

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| How to measure, and what to record | [references/measuring.md](references/measuring.md) |
| Queries, loops, large data, caching, timeouts, retries, jobs | [references/server-data.md](references/server-data.md) |
| Reviewing a change for performance | [references/review.md](references/review.md) |
| Finding faster versions of changed code, and proving them with a benchmark | [references/opportunities.md](references/opportunities.md) |
| Page load speed and images | The `web-testing` skill's `references/performance.md` and `references/images.md` |
| A test that becomes slower | The `definition-of-done` skill's performance review |
