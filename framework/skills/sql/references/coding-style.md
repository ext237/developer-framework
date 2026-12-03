# SQL coding style

The format here is an example. Use the project's recorded convention when it has one.

1. Write keywords in uppercase: `SELECT`, `FROM`, `WHERE`.
2. Write names in lowercase `snake_case`.
3. Put each main clause on its own line. Indent continued lines by four spaces.
4. Name each column in `SELECT` and `INSERT`. Do not depend on column order.
5. Use explicit `JOIN ... ON`. Do not join tables with commas in `FROM`.
6. Give each table an alias when the query has more than one table. Use short, clear aliases.
7. Write a comment above a query that has a non-obvious reason, such as a forced index.

```sql
SELECT
    i.invoice_id,
    i.total_amount,
    c.customer_name
FROM invoices AS i
JOIN customers AS c ON c.customer_id = i.customer_id
WHERE i.account_id = :authorized_account_id
ORDER BY i.created_at DESC, i.invoice_id DESC
LIMIT :page_size;
```

## Run the linter

```sh
sqlfluff lint database/ --dialect postgres
sqlfluff format database/ --dialect postgres
```

Set the dialect to the project's engine. Keep the settings in `.sqlfluff`.
