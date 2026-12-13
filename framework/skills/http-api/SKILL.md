---
name: http-api
description: Standards for HTTP APIs that a project provides or calls - OpenAPI contracts, naming, versions, authentication and authorization, validation, status codes and problem details, pagination, idempotency, caching, rate limits, client timeouts and retries, and contract and security testing. Use when designing, changing, reviewing, or testing an API endpoint, an OpenAPI file, a webhook, or code that calls another service's API.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# HTTP APIs

These rules apply in each language and framework. The language or framework skill gives the code: `php`, `laravel`, `wordpress`, `python`, `javascript`, or `csharp`.

## Always apply

1. Describe each provided API in one OpenAPI file. Generate documentation and clients from it. Do not edit generated files.
2. Authenticate each protected request. Derive the caller from the verified token or session, never from a request field.
3. Authorize each operation, record, and field. A valid record ID is not permission.
4. Validate each request body, query, and header at runtime against the contract. Limit sizes.
5. Return only the fields the caller has permission to see.
6. Use the documented status codes, and the problem details format (RFC 9457) for errors. Never return stack traces, SQL, or secrets.
7. Do not change data in a `GET` request.
8. Give each list a stable order, a page size limit, and a cursor or page token.
9. Make retried writes safe with an idempotency key or a version check.
10. Set a timeout on each outgoing call. Retry only safe or idempotent calls, a limited number of times.
11. Do not break a published contract. Add fields. Remove or rename only in a new version, after a deprecation period.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| OpenAPI, paths, names, versions, deprecation, the API guide | [references/contract.md](references/contract.md) |
| Status codes, problem details, validation errors | [references/errors.md](references/errors.md) |
| Pagination, filters, idempotency, concurrent edits, caching, partial updates | [references/collections.md](references/collections.md) |
| Calling another API: timeouts, retries, webhooks, outgoing URLs | [references/clients.md](references/clients.md) |
| Authentication, authorization, CORS, CSRF, hosts, rate limits, scanning | [references/security.md](references/security.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing an API change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools and files

- [tools.json](tools.json): Spectral for contract linting and Schemathesis for contract tests. The `security-review` skill lists ZAP.
- [assets/openapi-template.yaml](assets/openapi-template.yaml): a starting OpenAPI 3.1 file. Replace the names, paths, and fields with the project's own. Keep its security, problem details, and pagination patterns.
- [assets/api-guide-template.md](assets/api-guide-template.md): the outline of the guide for API users.
