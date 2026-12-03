# Schema design

## Keys and types

1. Give each table a primary key. Use a generated integer or a UUID, as the project records. UUID version 7 keeps index order close to insert order.
2. Add a foreign key for each reference. Choose `ON DELETE` behavior on purpose: `RESTRICT`, `CASCADE`, or `SET NULL`.
3. Use exact types: `numeric` or `decimal` for money, `timestamptz` or the engine's UTC timestamp for instants, `date` for calendar dates.
4. Store text as UTF-8. In MySQL, use `utf8mb4`.
5. Use `NOT NULL` unless "no value" has a meaning. Write the meaning in a comment.
6. Use a `CHECK` constraint or a lookup table for a closed set of values.
7. Add a `UNIQUE` constraint for each natural key, such as an email per account.

## Naming

The names here are examples. Use the project's recorded convention when it has one.

| Object | Form | Example |
| --- | --- | --- |
| Table | `snake_case`, plural or singular as the project records | `invoices` |
| Column | `snake_case` | `created_at` |
| Foreign key column | Referenced entity + `_id` | `customer_id` |
| Index | Table + columns + `_idx` | `invoices_account_id_created_at_idx` |
| Constraint | Table + columns + type | `invoices_customer_id_fkey` |

1. Use one name for one thing in each table. Do not call it `client_id` in one table and `customer_id` in another.
2. Do not use reserved words as names.
3. Do not rename an object that deployed code uses without a migration plan.

## Records the project keeps

1. A data dictionary: each table, its owner component, and the meaning of each column.
2. The delete behavior of each relationship.
3. The time zone rule for each time column.
