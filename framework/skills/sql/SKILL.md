---
name: sql
description: SQL and relational database standards for schema design, safe and permission-scoped queries, transactions, migrations, query performance, formatting, and testing, for PostgreSQL, MySQL, MariaDB, SQL Server, and SQLite. Use when writing, changing, reviewing, or testing SQL, a schema, a migration, or code that queries a relational database.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# SQL

These rules apply to SQL in each language and framework. A framework skill, such as `laravel` or `wordpress`, gives its own query and migration API for the same rules.

## Always apply

1. Record the database engine and its version. Test with that engine. Another engine or a mock does not prove its behavior.
2. Pass each value as a bound parameter. Never build SQL from strings that contain input.
3. Allowlist each table, column, sort direction, and operator name that comes from input.
4. Scope each query to the acting user's permitted records before rows return. Use the same scope for counts, search, exports, and totals.
5. Select only the columns the caller has permission to see. Do not use `SELECT *` in application code.
6. Give each list a stable `ORDER BY` and a page size limit.
7. Put writes that must succeed together in one transaction. Do not call a network service inside it.
8. Put each schema change in a versioned migration. Never edit a migration that has run in a shared environment.
9. Enforce data rules with constraints: `NOT NULL`, `UNIQUE`, `CHECK`, and foreign keys.
10. Connect with a database user that has only the rights the application needs.
11. Delete or remake a database only on an error that proves damage. For SQLite, only `SQLITE_CORRUPT` and `SQLITE_NOTADB` prove damage. Set a busy timeout and write-ahead logging, and wait on `SQLITE_BUSY`. Test the recovery with the database held open by a second connection.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Injection, scoped reads and writes, database users, secrets, logs | [references/security.md](references/security.md) |
| Schema design, keys, types, constraints, naming | [references/schema.md](references/schema.md) |
| Transactions, locks, isolation, retries, idempotency | [references/transactions.md](references/transactions.md) |
| Migrations, deployment order, backups, recovery | [references/migrations.md](references/migrations.md) |
| Slow queries, query plans, indexes, N+1 queries, pagination | [references/performance.md](references/performance.md) |
| Formatting, file layout, running the linter | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools

- [tools.json](tools.json): SQLFluff, and the engine's own command-line client.
