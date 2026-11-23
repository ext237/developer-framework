# Laravel Application Standard

**Use when:** The PHP project uses Laravel.

**Depends on:** `php.md` and the applicable `api.md` or `sql.md` guidance.

## Laravel component boundaries

1. Record the approved Laravel version and supported PHP version.
2. Commit Composer dependencies and Laravel configuration changes together.
3. Keep controllers responsible for transport input and output mapping.
4. Put reusable domain decisions in named application or domain services.
5. Put authorization in a single trusted policy or service boundary.
6. Use request validation for untrusted values before executing domain operations.
7. Never use browser validation as proof of valid server input.
8. Do not add business logic to model observers without an approved reason.
9. Document events, listeners, middleware, and queued operations that alter state.

## Authentication and authorization

1. Use the configured authentication guard for each route.
2. Derive actor identity from a verified session or approved service credential.
3. Evaluate current permissions for each protected operation.
4. Authorize object ownership, Account scope, and field visibility when applicable.
5. Recheck authorization for jobs that run after an actor loses access.
6. Use CSRF protection for state-changing requests with session authentication.
7. Treat policy checks in views as display control, not server authorization.
8. Return safe denial responses. Do not reveal private record names to denied users.

## Data access and transactions

1. Keep database writes inside the approved application service boundary.
2. Use Eloquent relationships or typed query services without unbounded queries.
3. Detect N+1 queries in integration tests that load lists.
4. Apply tenant and scope predicates before database rows are returned.
5. Group dependent writes in one transaction when the approved contract requires atomicity.
6. Use the approved retry policy for deadlocks and version conflicts.
7. Put external API calls outside database transactions.
8. Use a durable outbox or approved queue handoff for required post-commit work.
9. Use versioned migrations. Test upgrades with the target database engine.
10. Do not assume a failed DDL statement can be rolled back.

## Service and job design

1. Name a service for its business responsibility, not for a Laravel service container.
2. Use typed request objects for multi-option public operations.
3. Give named methods meaningful PHPDoc headers and explicit result types.
4. Define queue timeout, retry limit, backoff, and idempotency when jobs change state.
5. Prevent duplicate delivery from creating duplicate business effects.
6. Stop processing when a required dependency or security context is missing.
7. Use consistent result and error mapping between HTTP, queue, and command paths.
8. Emit safe structured events for important failures and job transitions.

## Laravel testing

1. Test policies with allowed, denied, revoked, and cross-Account actors when applicable.
2. Test request validation for missing, malformed, oversized, and unexpected inputs.
3. Test database transactions with the selected real database engine.
4. Test queue retries and duplicates with actual idempotency assertions.
5. Test session and CSRF behavior when the application uses browser sessions.
6. Test migrations against a clean database and a supported older schema.
7. Do not accept an SQLite-only run as proof of MySQL or PostgreSQL behavior.
8. Run Laravel Pint, the approved static analyzer, and the configured PHP test runner.
9. Record actual check results in the task acceptance report.

## Review checklist

- Does each route have the required authentication and authorization boundary?
- Does each data query apply the correct scope before returning data?
- Does each write use the approved transaction and audit behavior?
- Does each queued operation define failure and retry behavior?
- Do negative tests prove that forbidden actors cannot act?

## Trusted request and view boundaries

1. Read `html.md` when Laravel views or forms are changed.
2. Read `css.md` when Blade or frontend templates affect shared styles.
3. Keep domain decisions in server services, not in Blade templates.
4. Use trusted guards and policies before protected model reads and writes.
5. Check the actor's capability for each target record and field separately.
6. Reject extra form inputs that attempt to change protected model attributes.
7. Filter protected fields before passing records to views or API resources.
8. Do not rely on Eloquent mass-assignment restrictions as the sole permission check.
9. Configure and test trusted hosts for each HTTP entry point.
10. Do not trust forwarded host headers without an approved reverse proxy.
11. Start local Laravel HTTP services with explicit `127.0.0.1` binding.
12. Apply authentication and authorization to internal Artisan and queued operations when they access protected data.
13. Add negative feature tests for modified IDs, roles, hidden inputs, and protected fields.

## Laravel performance review

1. Check database query counts and eager loading in affected request paths.
2. Inspect slow queries and pagination with representative data sizes.
3. Move slow external work outside active database transactions when safe.
4. Bound queue jobs, retries, batch sizes, and memory use.
5. Measure request time, query time, and background job duration when affected.
6. Preserve policy checks and protected cache boundaries during optimization.
7. Record the result in the required performance impact assessment.

## Source structure check

Run `python3 standards/shared/tools/check_code_structure.py <changed-source-paths>` after code changes.
Use the matching language analyzer and record the result.
A missing parser or manual check is NOT VERIFIED, not PASS.
Refactor oversized functions or components before accepting the change.

## Identifier naming and code formatting

### Platform and toolchain rules

- Follow the selected Laravel version and its installed Pint preset for PHP style.
- Preserve Laravel method contracts, relationship method names, route placeholders, and model binding keys.
- Use the exact framework-defined magic method, lifecycle hook, and configuration key names.

### Project conventions

- Name controllers, models, policies, jobs, requests, and actions by their domain role.
- Use singular `PascalCase` model names and descriptive `camelCase` relationship methods.
- Name policy methods after their authorized action, such as `view`, `create`, or `update`.
- Use explicit route names such as `orders.show`; preserve public names when they already exist.
- Keep database column, foreign-key, and table naming consistent with the selected Laravel migration conventions.
- Use four spaces in PHP and two spaces in Blade, CSS, and JavaScript in this template.

### Verification

Run the installed Laravel Pint check command and framework tests. Do not install Pint without approval.

**Reference:** https://laravel.com/docs/12.x/pint

## File names and file placement

### Platform and toolchain rules

- Keep Laravel's native `app/`, `bootstrap/`, `config/`, `routes/`, `resources/`, and `storage/` owners.
- Keep route declarations in the native `routes/` directory.
- Keep Blade view files under `resources/views/` with the `.blade.php` suffix.
- Use the migration filename pattern generated by Laravel, such as `YYYY_MM_DD_HHMMSS_create_orders_table.php`.
- Keep migrations in `database/migrations/` and seeders in `database/seeders/`.
- Keep the Laravel public entry in `public/index.php`.
- Match PSR-4 class paths and case to the configured namespace mapping.

### Project conventions

- Put controllers in `app/Http/Controllers/` and form requests in `app/Http/Requests/`.
- Put Eloquent models in `app/Models/` and policies in `app/Policies/`.
- Put new services or actions under one approved `app/` owner.
- Name a controller `OrderController.php` and its request `StoreOrderRequest.php`.
- Put source styles and scripts in `resources/css/` and `resources/js/`.
- Use `tests/Unit/` for isolated logic and `tests/Feature/` for request tests.
- Use `storage/logs/` only for file-based log channels.
- Keep writable private data in the approved `storage/app/` location.
- Do not add root `src/`, `views/`, `logs/`, or duplicate asset directories.
- Preserve public route names, view names, and file paths when changing code.

## Laravel log destination

Use `storage/logs/` only when the configured Laravel channel writes file logs.
Use the selected log channel's rotation and retention configuration.
Do not create a second project-root log directory.

**Reference:** https://laravel.com/docs/logging
