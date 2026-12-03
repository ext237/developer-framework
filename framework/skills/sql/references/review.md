# SQL review checks

Run these with the checks in [security.md](security.md).

- Each list has a stable `ORDER BY` and a size limit.
- No `SELECT *` in application code.
- Constraints enforce the data rules. Each foreign key has a chosen delete behavior.
- Money uses an exact type. Instants use a time-zone-aware type.
- Writes that belong together are in one short transaction, with no network call inside it.
- Concurrent edits are detected with a version check or a lock.
- The new migration does not edit an applied one. Large-table changes avoid long locks.
- A destructive migration has a tested backup and written recovery steps.
- New queries on large tables have a query plan. New indexes have a measured reason.
- SQLFluff passes, and tests ran on the production engine. The results are recorded.
