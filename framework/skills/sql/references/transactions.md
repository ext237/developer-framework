# Transactions and concurrency

1. Start and end each business transaction in one place in the code.
2. Keep transactions short. Do not wait for a user, a network call, or a file inside one.
3. Use the engine's default isolation level unless the operation needs a stronger one. Record the reason when you change it.
4. When two transactions lock the same tables, lock them in the same order.
5. Retry a transaction after a deadlock or a serialization failure. Retry three times at most, with a short random wait.
6. Detect lost updates with a version column: `UPDATE ... SET version = version + 1 WHERE id = :id AND version = :expected_version`. Zero changed rows means a conflict.
7. Use `SELECT ... FOR UPDATE` only when the row must not change before your write.
8. Give each repeatable request an idempotency key. Store it with a `UNIQUE` constraint, so a second request does not repeat the effect.
9. Write an outbox row in the same transaction when a message or email must follow a commit. A worker sends it after the commit.
10. Know which schema changes your engine can roll back. MySQL commits most schema changes at once, even inside a transaction.
