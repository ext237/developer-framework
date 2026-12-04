# Performance review checks

Each check matches a rule in `SKILL.md` or in a reference that it links.

- The pull request states the impact: "No impact" with a reason, "Measure" with results, or "Not checked" with the reason.
- A change to a loop, a query, a request, a file, or a job has a measurement, not "No impact".
- The before and after measurements use the same data and the same environment.
- No claim of a faster result is without a measurement.
- No query or request runs inside a loop when one query can get the rows.
- Each list, file, and result that can grow has a limit, a page, or a stream.
- Each call to another service has a timeout. Retries are only on calls that are safe to repeat.
- A request that can arrive twice does not do the work twice.
- A cache does not show private data to another user.
- No change goes over a budget without the owner's approval.
