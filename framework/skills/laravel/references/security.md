# Laravel security

The `php` skill's `references/security.md` applies. This file gives the Laravel functions for its rules.

## Authentication and authorization

1. Put the `auth` middleware, with the right guard, on each protected route.
2. Authorize each action with a policy method: `view`, `create`, `update`, `delete`. Call it in the controller or the form request.
3. Check the record, not only the user's role. A policy compares the record's owner or team with the user.
4. Scope queries to the user's tenant or team before rows return. A global scope or a query scope does this in one place.
5. A `@can` check in Blade only hides a control. The controller still authorizes.
6. Check authorization again in a queued job when the user can lose access before the job runs.
7. Return 403 or 404 for a denied record, as the product decides. Do not show the record's name in the error.

## Input and mass assignment

1. Validate with a form request. Pass only `$request->validated()` or `$request->safe()->only([...])` to the model.
2. List `$fillable` fields. Leave out owner, role, team, and status fields that a user must not set.
3. Check each field the user changes against the policy. Mass assignment protection is not a permission check.
4. Validate uploaded files by MIME type and size. Store them on a private disk, and serve them through a controller that authorizes.

## Requests and sessions

1. Keep the framework's CSRF middleware on web routes. Add `@csrf` to each form.
2. Use Sanctum or Passport for API tokens. Give each token only the abilities it needs.
3. Set the trusted hosts and the trusted proxies. Do not trust `X-Forwarded-*` headers from any source.
4. Apply rate limits to login, password reset, and public API routes.
5. Start a local server with `php artisan serve --host=127.0.0.1`.

## Output and errors

1. Use `{{ }}` in Blade. Use `{!! !!}` only for HTML that the application cleaned.
2. Keep `APP_DEBUG=false` in production. The debug page shows settings and code.
3. Do not log request bodies, passwords, or tokens.

## Queries

1. Use Eloquent or the query builder. In raw SQL, pass values as bindings: `whereRaw('total > ?', [$amount])`.
2. Allowlist column names that come from a request, such as a sort field.

## Security review checks

- Each protected route has the `auth` middleware and a policy check on the record.
- Queries apply the tenant or team scope before rows return.
- Models list `$fillable`. Protected fields are not in it. Controllers use only validated data.
- Each form has `@csrf`. API tokens have limited abilities.
- Blade uses `{{ }}`. Each `{!! !!}` has a reason.
- Raw SQL uses bindings. Sort and column names from requests are allowlisted.
- Debug is off in production. Trusted hosts and proxies are set.
- Files are on a private disk and served through an authorized route.
- Jobs check authorization again when access can change before they run.
