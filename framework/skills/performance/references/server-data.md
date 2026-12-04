# Server code and data

**Goal:** the code does the work once, reads only what it needs, and stays inside limits when the data grows.

The `sql` skill has the query rules. The framework skills, such as `laravel` and `wordpress`, have their own tools for the same problems.

## Queries and loops

1. Do not run a query inside a loop. Get all the rows with one query, then loop over the result.
2. Read only the columns and the rows that the code uses.
3. Check the query plan of a query that reads a growing table. Add an index when the plan reads the full table.
4. Do not parse, convert, or calculate the same value again in a loop. Do it once, before the loop.

## Large data

1. Page or stream each list, file, and result that can grow. Give each page a maximum size.
2. Limit the size of each upload and each request body.
3. Limit the memory and the disk space that one request or one job can use.

## Caching

1. Add a cache only after a measurement shows the need.
2. Define when each cached value becomes old, and what removes it.
3. A cache must not show one user's data to another user. Include the user or the account in the cache key when the data is private.

## Calls to other services

1. Give each call a timeout.
2. Retry only a call that is safe to repeat. Wait longer between each retry, and stop after a fixed number.
3. Do not call a service inside a database transaction. Finish the transaction first.
4. Define what the product does when the service is down.

## Requests and jobs that repeat

1. A request can arrive twice, such as after a network error. Use an idempotency key or a unique constraint, so that the second request does not repeat the work.
2. Make a long job able to start again from where it stopped.
3. A failure must not leave half-saved data. Use a transaction, or undo the steps.
