# Laravel coding style

The names here are examples. Use the project's recorded convention when it has one.

## Formatting

1. Run Laravel Pint with the `laravel` preset, or the project's `pint.json`. Do not format by hand.
2. Use four spaces in PHP. Use the project's front-end formatter for Blade, CSS, and JavaScript.

## Names

| Element | Form | Example |
| --- | --- | --- |
| Model | Singular `PascalCase` | `Order` |
| Table | Plural `snake_case` | `orders` |
| Foreign key | Singular model + `_id` | `customer_id` |
| Relation method | `camelCase`, plural for many | `customer()`, `lineItems()` |
| Controller | Model + `Controller` | `OrderController` |
| Form request | Action + model + `Request` | `StoreOrderRequest` |
| Policy | Model + `Policy` | `OrderPolicy` |
| Job | Verb + noun | `SendInvoice` |
| Route name | Plural resource + action | `orders.show` |

1. Keep Laravel method names unchanged: relations, scopes (`scopeActive`), accessors, policy methods, and lifecycle hooks.
2. Do not rename a public route name, a view name, or a table without a migration plan.

## PHPDoc

1. Follow the `php` skill's PHPDoc rules.
2. Add `@property` tags to models, or use Larastan, so the type checker knows the columns.

## Run the checks

```sh
vendor/bin/pint --test
vendor/bin/phpstan analyse
php artisan test
```
