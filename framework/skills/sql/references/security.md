# SQL security

## Injection

1. Bind each value: `WHERE id = $1`, `WHERE id = ?`, or `WHERE id = :id`.
2. A table name, a column name, or a sort direction cannot be a bound parameter. Map the input to a fixed list:

```python
SORT_COLUMNS = {"date": "created_at", "total": "total_amount"}
column = SORT_COLUMNS.get(request_sort, "created_at")
```

3. Do not escape input by hand. Escaping rules differ by engine and by character set.
4. Treat stored data as untrusted when it goes into dynamic SQL, such as a saved report filter.

## Scoped reads

The application derives the scope from a trusted authorization decision, never from a request field.

```sql
SELECT invoice_id, invoice_status, total_amount
FROM invoices
WHERE account_id = :authorized_account_id
    AND invoice_id = :invoice_id;
```

1. Apply the tenant or owner filter in each query, also in counts, search, exports, and reports.
2. A valid record ID in a request is not permission to read or change that record.
3. Return only the columns that the actor has permission to see.
4. Consider row-level security in PostgreSQL or SQL Server for a second layer. It does not replace the application check.

## Scoped writes

1. Include the scope in the `WHERE` clause of each `UPDATE` and `DELETE`.
2. Check the number of changed rows. Zero rows means not found or not permitted. Treat both the same way.
3. Do not let a request set owner, tenant, role, or status columns unless the actor has that permission.
4. Never run an `UPDATE` or `DELETE` without a `WHERE` clause in application code.

## Database users and secrets

1. Give the application user only `SELECT`, `INSERT`, `UPDATE`, and `DELETE` on its own tables.
2. Run migrations with a separate user that can change the schema.
3. Keep connection strings in the environment or a secret store, never in Git.
4. Use TLS for connections across a network.
5. Do not log SQL with bound values in production. Values can contain personal data.

## Security review checks

- Each value is bound. No input is joined into SQL text.
- Dynamic names come from a fixed allowlist.
- Each read, count, search, and export applies the acting user's scope.
- Each update and delete has a scoped `WHERE` clause and checks the changed row count.
- Protected columns cannot be set from a request.
- The application's database user has no schema rights.
- No connection secret is in Git. Production logs do not show bound values.
