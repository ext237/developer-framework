# SQL and Database Standard

**Use when:** The project reads, writes, migrates, or manages a relational database.

## Database contract

1. Record the database engine and supported version.
2. Use the selected engine for transaction and migration acceptance tests.
3. Define naming, key types, time formats, and ownership in the project data dictionary.
4. Keep schema changes in versioned migrations.
5. Record which application component owns each table and relationship.
6. Use explicit constraints for required integrity rules.
7. Document the expected null, uniqueness, and delete behavior for each relationship.
8. Do not treat a mock or another database engine as proof of target behavior.

## Safe queries

1. Use prepared statements or safe parameter binding for external values.
2. Allowlist dynamic table, column, sort, and operator names.
3. Restrict reads to the current actor and permitted scope before returning rows.
4. Apply field projection before protected data leaves the trusted database boundary.
5. Apply the same scope restrictions to counts, exports, search, and aggregates.
6. Use explicit ordering for stable pagination.
7. Put limits on untrusted list size and page size.
8. Avoid implicit cross joins and unbounded update or delete statements.
9. Do not place protected values in SQL debug logs.

### Example of a scoped read

```sql
SELECT invoice_id, invoice_status
FROM invoices
WHERE account_id = :authorized_account_id
  AND invoice_id = :invoice_id;
```

The service must derive `authorized_account_id` from a trusted authorization decision.

## Transactions and concurrency

1. Define the start and end of each business transaction.
2. Keep operations that require atomic success inside one transaction.
3. Avoid network calls while a database transaction is open.
4. Define the lock order for transactions that access multiple resources.
5. Define bounded retry behavior for transient deadlocks.
6. Use a version check when concurrent edits must detect conflicts.
7. Use an idempotency key when callers may repeat a state-changing request.
8. Commit related business audit state when the approved contract requires atomicity.
9. Use an approved outbox or post-commit mechanism for external effects.
10. Do not assume that all database engines can roll back schema changes.

## Migration safety

1. Write an upgrade procedure for every stateful schema change.
2. Define a recovery procedure before a migration that can destroy data.
3. Make migrations safe to run only under the approved deployment process.
4. Verify backup and restore steps before destructive changes.
5. Test against empty and populated databases with synthetic records.
6. Test a compatible older version when the migration changes existing data.
7. Review column defaults before adding a required field to populated tables.
8. Do not claim rollback support without an executed recovery test.

## Performance

1. Measure representative row counts before changing query design.
2. Inspect query plans for slow or frequent operations.
3. Add an index when measured access patterns justify it.
4. Measure insert and update cost after adding an index.
5. Detect N+1 queries in integration tests.
6. Record query count, latency, and database version in performance evidence.
7. Do not infer production capacity from one small local benchmark.

## Tests and review

1. Test allowed and denied actor access when data has permission boundaries.
2. Test cross-Account reads and writes when the application has tenants.
3. Test concurrent updates, deadlocks, and expected conflicts.
4. Test transaction rollback after an intentional failure.
5. Test migration upgrade and recovery with the real database engine.
6. Confirm that query results do not contain forbidden fields.
7. Reject unbounded queries and unsafe dynamic SQL.
8. Record the actual SQL test command, environment, results, and tested commit.

## Permission-scoped data operations

1. Derive the acting identity from trusted application context.
2. Apply current record and tenant authorization before selecting protected rows.
3. Filter selected columns to fields the actor may read.
4. Check write permission for each target row and protected field.
5. Do not treat a valid submitted row ID as permission to change that row.
6. Validate write values and use parameterized statements.
7. Reject mass assignment to owner, role, tenant, and other protected columns.
8. Test direct ID substitution, unauthorized writes, and response disclosure.
9. Do not use database connectivity alone as proof of user authorization.

## Query performance review

1. Inspect actual query plans for new or changed high-volume data access.
2. Check filter selectivity, index use, sort cost, and pagination behavior.
3. Measure query count, elapsed time, and affected row count on representative data.
4. Evaluate index effects on writes and storage before adding an index.
5. Preserve permission filters, transaction safety, and stable results.
6. Record the result in the required performance impact assessment.

## Source structure check

Run `python3 tools/check_code_structure.py <changed-source-paths>` after code changes.
Use the matching language analyzer and record the result.
A missing parser or manual check is NOT VERIFIED, not PASS.
Refactor oversized functions or components before accepting the change.

## File placement, directory layout, and naming

- Keep standalone SQL migrations in `database/migrations/`, unless a framework owns them.
- Use sortable migration names: `YYYYMMDDHHMMSS_change_description.sql`.
- Use lowercase snake_case for migration name descriptions and SQL objects by default.
- Keep seed data in `database/seeds/` only when the project needs repeatable seeds.
- Keep checked-in shared queries in `database/queries/`, with names based on intent.
- Keep schema-as-code in one approved `database/schema/` owner when this model applies.
- Do not create `sql/`, `db/`, and `database/` as competing roots for the same purpose.
- Follow Laravel's native migrations when working in Laravel.
- Do not edit an applied migration; add a new migration with an approved order.
- Keep test database fixtures under the test owner, never beside live user data.
- Keep database data files, dumps, transaction logs, and backups outside the repository.
- Keep generated migration reports in disposable test output, not migration source directories.
- Record the DB engine and migration runner before choosing a filename extension.
