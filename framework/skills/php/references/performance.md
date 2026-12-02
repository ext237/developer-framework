# Performance

1. Check algorithm cost, repeated conversions, allocations, and memory use.
2. Do not query the database or call external services inside a loop when one batched call can do the work.
3. Stream or batch large input and output. Do not load all records into memory.
4. Cache repeated expensive results, and clear the cache when the source data changes.
5. Keep permission checks when adding caching or optimizing queries. A cache must not leak one user's data to another.
6. Measure request time, memory, and query count for affected operations before and after a change that can affect performance. Record the numbers.
