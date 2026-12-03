# API review checks

Run these with the checks in [security.md](security.md) and the language skill's review checks.

- The OpenAPI file describes the change, and Spectral passes.
- The change does not break the published contract, or it is in a new version with a deprecation plan.
- Inputs are validated against the contract, with size limits.
- Status codes follow [errors.md](errors.md). Errors use problem details.
- Lists have a stable order, a page size limit, and the caller's scope.
- Creates that clients can repeat accept an idempotency key. Edits detect stale versions.
- Private responses are not cached in shared caches.
- Outgoing calls have timeouts and limited retries.
- Generated code was regenerated, not edited.
- Contract and permission tests ran. The results are recorded.
