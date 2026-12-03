# Laravel review checks

Run these with the checks in [security.md](security.md) and the `php` skill's review checks.

- Controllers map requests and responses only. Business rules are in services or actions.
- Each request uses a form request or `validate()`, and only validated data reaches the model.
- Each protected action calls a policy with the record.
- API responses use resource classes.
- Lists load relations with `with()` and use pagination. Lazy loading is prevented outside production.
- Writes that belong together use one transaction. No external call runs inside it.
- Jobs set tries, timeout, and backoff, and are safe to run twice.
- New migrations have `down()` or a reason, and no applied migration changed.
- `env()` is used only in `config/` files.
- No new Composer package without approval.
- Pint, Larastan, and the tests ran. The commands and results are recorded.
