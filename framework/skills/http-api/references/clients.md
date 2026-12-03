# Calling other APIs

1. Treat each response as untrusted, also from a well-known provider. Validate it before use.
2. Set a connect timeout and a total timeout on each call. Choose the values from the provider's limits.
3. Retry only on network errors, 429, and 5xx responses. Retry 3 times at most, with a growing, random wait. Follow `Retry-After`.
4. Retry a write only with an idempotency key, or when the provider documents it as safe.
5. Stop calling a failing provider for a short time after repeated failures, so it can recover.
6. Show a clear error, or use stored data, when a provider is down. Document which.
7. Keep credentials out of URLs, logs, and errors. Send them in headers.
8. When the server fetches a URL that a user supplied, allow only approved hosts and `https`. Block private and local addresses. Check each redirect again.
9. Pin the provider's API version in each request when the provider supports it.

## Webhooks

1. Verify the signature of each webhook with the shared secret before you trust it.
2. Reject a webhook with an old timestamp, to block replays.
3. Store the event ID. Ignore an event you already processed.
4. Respond with 2xx before the provider's timeout. Do the work in a queue.
