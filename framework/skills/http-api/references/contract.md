# API contract

## OpenAPI

1. Keep one OpenAPI file for each provided API, such as `api/openapi.yaml`. Use OpenAPI 3.1, or a later version that the project's tools support.
2. Describe each operation: its purpose, parameters, request body, each response, errors, and the security it needs.
3. Give each operation a unique `operationId`: verb + resource, such as `listOrders` or `createOrder`.
4. Put shared schemas in `components/schemas`. Mark required fields. Set `additionalProperties: false` when unknown fields are rejected.
5. Give each field a type, a format, and limits: `maxLength`, `minimum`, `maxItems`.
6. Add an example for each request and response. Use synthetic data.
7. Run Spectral on the file in CI.
8. Generate clients and server stubs from the file. Keep generated code in its own folder, and do not edit it by hand.

## Names

The names here are examples. Use the project's recorded convention when it has one.

| Element | Form | Example |
| --- | --- | --- |
| Path | Plural nouns, lowercase kebab-case | `/orders/{orderId}/line-items` |
| Field | One case for the whole API, such as `camelCase` | `createdAt` |
| Error type | A stable URI or code for the failure kind | `https://example.com/problems/order-locked` |
| Header | Standard names first. Avoid new `X-` headers. | `Idempotency-Key` |

1. Use nouns in paths and HTTP methods for actions. Use a sub-resource for an action that does not fit: `POST /orders/{orderId}/cancellation`.
2. Use ISO 8601 for dates and times, with a time zone: `2026-12-03T14:30:00Z`.
3. Send money as a string or an integer of the smallest unit, with a currency code. Do not use floating point.

## Versions and changes

1. Put the major version in the path or in a header, as the project records: `/v1/orders`.
2. These changes are safe in one version: a new endpoint, a new optional field, a new response field.
3. These changes need a new version: a removed or renamed field, a changed type, or a changed status code. An optional field that becomes required also needs one.
4. Mark an old field or endpoint `deprecated: true`. Send the `Deprecation` and `Sunset` headers. Give users a date and a replacement.
5. Do not add an endpoint only to make a test or a client easier.

## API guide

Write a guide for API users from [../assets/api-guide-template.md](../assets/api-guide-template.md). Link it to the OpenAPI file.
