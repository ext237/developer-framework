# Query performance

1. Measure with realistic row counts. A query that runs in 5 ms on 100 rows can time out on 1 million.
2. Read the query plan for each new or changed query on a large table. Use `EXPLAIN ANALYZE` in PostgreSQL and MySQL 8, or the actual plan in SQL Server.
3. Add an index for a measured access pattern. Put equality columns first, then range or sort columns.
4. Measure the cost of each new index on inserts, updates, and storage.
5. Do not wrap an indexed column in a function in a `WHERE` clause. The index then does not apply.
6. Find N+1 queries in integration tests: count the queries for one list request.
7. Use keyset pagination for deep pages: `WHERE (created_at, id) < (:last_created_at, :last_id)`. `OFFSET` gets slower on each page.
8. Load large results in batches.
9. Keep the permission scope and stable ordering when you change a query for speed.
10. Record the row counts, the plan, the query time, and the engine version.
