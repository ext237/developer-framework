# Eloquent, migrations, and queues

The `sql` skill applies to schema design, raw queries, and migrations.

## Queries

1. Load relations with `with()` before a loop. Turn on `Model::preventLazyLoading()` outside production, so an N+1 query fails.
2. Paginate each list. Do not call `all()` or `get()` on a table that can grow.
3. Use `chunkById()` or `lazyById()` to process many rows.
4. Select only the columns you need for large lists.
5. Use casts for dates, enums, money, and JSON columns.

## Transactions

1. Put writes that must succeed together in `DB::transaction()`.
2. Do not call an external API or send mail inside a transaction.
3. Dispatch a job after the commit: `->afterCommit()`, or set `after_commit` on the queue connection.
4. Use a version column or `lockForUpdate()` when two users can change the same record.

## Migrations

1. Create each migration with `php artisan make:migration`. Keep its file name.
2. Give each migration a `down()` method, or state in a comment why it cannot be reversed.
3. Add a required column to a full table in steps: add it as nullable, fill it, then make it required.
4. Test each migration on the same database engine as production. SQLite does not prove MySQL or PostgreSQL behavior.
5. Do not edit a migration that has run in a shared environment. Add a new one.

## Queues and jobs

1. Set `$tries`, `$timeout`, and `$backoff` on each job that changes data.
2. Make each job safe to run twice. Use a unique key, `ShouldBeUnique`, or a check before the write.
3. Pass model IDs, or models with `SerializesModels`. Do not pass large data in the job.
4. Stop a job when a required record or permission is missing. Do not guess.
5. Log job failures with the job ID. Use the `failed()` method for cleanup.

## Caching

1. Include the user or tenant in the key of each cached value that holds private data.
2. Clear or update the cache in the same code that changes the data.
