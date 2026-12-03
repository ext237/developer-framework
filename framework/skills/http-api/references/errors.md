# Status codes and errors

## Status codes

| Code | Use for |
| --- | --- |
| 200 | Success with a body |
| 201 | A record was created. Add a `Location` header. |
| 202 | The work was accepted and runs later. Return a status URL. |
| 204 | Success with no body |
| 400 | The request is malformed: bad JSON, a wrong type |
| 401 | Authentication is missing or not valid |
| 403 | The caller is known but not permitted |
| 404 | The record does not exist, or the caller has no permission to know that it exists |
| 409 | A state conflict, such as a duplicate or a stale version |
| 412 | An `If-Match` version did not match |
| 415 | The content type is not supported |
| 422 | The request is well formed, but a value breaks a rule |
| 429 | Too many requests. Add `Retry-After`. |
| 500 | An unexpected server error |
| 503 | The service or a dependency is not available. Add `Retry-After` when known. |

1. Choose 403 or 404 for a denied record by the product rule, and use it the same way everywhere.
2. Do not return 200 with an error in the body.
3. Return success only after the data is stored.

## Problem details

Use the `application/problem+json` format from RFC 9457 for each error:

```json
{
    "type": "https://example.com/problems/validation",
    "title": "The request has invalid fields.",
    "status": 422,
    "detail": "2 fields are not valid.",
    "instance": "/orders",
    "errors": [
        { "pointer": "/quantity", "detail": "Must be 1 or more." },
        { "pointer": "/deliveryDate", "detail": "Must be a future date." }
    ],
    "correlationId": "4f1c2a"
}
```

1. Keep `type` stable for each kind of failure. Clients use it in code.
2. Tell the caller how to fix safe input errors. List each field with a JSON pointer.
3. Never put stack traces, SQL, file paths, secrets, or another user's data in an error.
4. Give each response a correlation ID. Log the same ID on the server.
