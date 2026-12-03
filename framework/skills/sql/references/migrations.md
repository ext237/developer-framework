# Migrations

1. Use the project's migration runner, such as the framework's, Flyway, or Alembic. Keep the file names that it creates.
2. Never rename, edit, or delete a migration that has run in a shared environment. Add a new one.
3. Write the deployment steps for each change to data that already exists.
4. Make changes in steps when old and new application versions run at the same time:
   1. Add the new column or table. Keep the old one.
   2. Deploy code that writes both and reads the new one.
   3. Copy the old data.
   4. Remove the old column in a later release.
5. Add a required column to a full table as nullable first. Fill it, then add `NOT NULL`.
6. Create indexes on large tables without a long lock: `CREATE INDEX CONCURRENTLY` in PostgreSQL, or online DDL in MySQL.
7. Take and test a backup before a migration that deletes or changes data. Write the recovery steps first.
8. Do not claim that a migration can be reversed until you run the reverse on a copy.
9. Test each migration on an empty database and on a copy with realistic, synthetic data.

## File layout without a migration runner

```text
database/migrations/20261203143000_add_order_status.sql
database/queries/recent_orders.sql
database/seeds/          Only when the project approves seed data
```

Keep database files, dumps, and backups out of Git.
