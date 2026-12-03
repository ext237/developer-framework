# Lists, repeated requests, and caching

## Pagination and filters

1. Give each list a default page size and a maximum, such as 50 and 200.
2. Use a cursor for large or changing lists. Return it as `nextCursor`, or in a `Link` header.
3. Sort by a stable key, with a unique last key: `createdAt` then `id`.
4. Return 400 for a cursor that is not valid. Do not start from the first page without telling the caller.
5. Allowlist filter and sort fields.
6. Apply the caller's permission scope to lists, counts, search suggestions, and exports.

## Idempotency

1. `GET`, `PUT`, and `DELETE` must be safe to repeat.
2. Accept an `Idempotency-Key` header on `POST` requests that create records or charge money.
3. Store the key with the result. A repeated key returns the first result and does not repeat the effect.
4. Document what a client gets when it repeats a request.

## Concurrent edits

1. Return an `ETag` with each record.
2. Require `If-Match` on `PUT`, `PATCH`, and `DELETE` when two users can edit one record.
3. Return 412 when the version does not match. The client loads the new version and tries again.

## Partial updates

1. Use `PATCH` with JSON Merge Patch (RFC 7396) for simple partial updates.
2. Check permission for each field that the patch changes.

## Caching

1. Send `Cache-Control` on each response.
2. Use `private, no-store` for responses with private data, unless a reviewed cache key includes the user.
3. Never put a user's private response in a shared cache or a CDN.
4. Use `ETag` and `If-None-Match` so clients can reuse an unchanged response. A 304 response still needs authorization.
5. Clear or update cached data when the record changes.

## Focused endpoints

1. Add an endpoint for a partial page update when the page needs it. It has its own authentication and authorization.
2. Keep each response small. Return only the fields the screen uses.
3. Measure the saved requests against the extra server work.
