# Architecture

How the product is built: its parts, how they connect, and what each part can use.

**Updated with commit:** [commit]

Replace each part in [square brackets] with facts from the code. Delete this line.

## Overview

[Two or three sentences: what the product does, and its main parts.]

```mermaid
flowchart LR
    ui[Web UI] --> orders[Orders]
    orders --> payments[Payments]
    orders --> db[(Database)]
    payments --> gateway[Payment gateway]
```

## Components

| ID | Paths | Job | Public interface |
| --- | --- | --- | --- |
| `ui` | `src/ui/` | Pages and forms | None |
| `orders` | `src/orders/` | Creates and tracks orders | `OrderService` |
| `payments` | `src/payments/` | Takes payments | `PaymentService` |

## Allowed dependencies

Only these dependencies are allowed. A new dependency needs an accepted decision record.

| Source | Target | How |
| --- | --- | --- |
| `ui` | `orders` | Calls `OrderService` |
| `orders` | `payments` | Calls `PaymentService` |

Not allowed, by name:

- `ui` does not query the database.
- `payments` does not call `orders`.

## Services and storage

| Service or store | Used by | Purpose |
| --- | --- | --- |
| PostgreSQL | `orders` | Orders and customers |
| Payment gateway | `payments` | Card payments |

## Security boundaries

- [Where untrusted input enters, such as the web forms and the API.]
- [Where the code checks permissions, such as `OrderService` for each order.]

## Decisions

- [JAMES-ADR-001: Use PostgreSQL](decisions/JAMES-ADR-001-use-postgres.md)
