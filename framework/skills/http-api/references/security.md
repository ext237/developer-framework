# API security

## Authentication and authorization

1. Require authentication on each endpoint unless the contract marks it public.
2. Validate each token: signature, issuer, audience, expiry, and the allowed algorithm.
3. Derive the caller from the verified token or session. Never accept a user ID or a role from the request as identity.
4. Authorize the operation, the record, and each field that the caller reads or writes.
5. Reject fields that the caller has no permission to set, such as `ownerId` or `role`.
6. Require authentication on internal and `localhost` APIs too.

## Browser callers

1. Protect session-cookie requests that change data with a CSRF token or `SameSite` cookies plus an `Origin` check.
2. Allow CORS only for exact, approved origins. Never reflect any `Origin`. Never combine `*` with credentials.
3. CORS and CSRF do not replace authorization.

## Hosts and transport

1. Use HTTPS outside local development.
2. Allow only the expected `Host` values. Reject others.
3. Trust `X-Forwarded-*` headers only from the known proxy.
4. Bind a local service to `127.0.0.1`, not `0.0.0.0`.

## Limits

1. Limit request body size, field lengths, list sizes, and page sizes.
2. Apply rate limits to each caller, and stricter limits to login and password reset.
3. Return 429 with `Retry-After`.

## Scanning

1. Run ZAP or an approved scanner only against a disposable test environment that you are allowed to scan. Follow the `security-review` skill.
2. A scanner in a container does not reach the host's `127.0.0.1`. Use the approved network setup.
3. A clean scan does not prove authorization. Also run the allowed and denied tests in [testing.md](testing.md).

## Security review checks

- Each endpoint requires authentication, or the contract marks it public.
- Tokens are fully validated. The caller comes from the token or session.
- Each record and field is authorized. Protected fields cannot be set.
- Errors contain no internal details.
- CORS allows exact origins only. Cookie-based writes have CSRF protection.
- Hosts are allowlisted, and local services bind to `127.0.0.1`.
- Sizes and rates are limited.
- Outgoing calls to user-supplied URLs are restricted to approved hosts.
