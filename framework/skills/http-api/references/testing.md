# API testing

1. Test each operation in the contract. Each published endpoint has a direct test.
2. Run contract tests that compare real responses with the OpenAPI file, such as Schemathesis against a test server.
3. Test valid, missing, extra, oversized, and malformed input.
4. Test no authentication, a denied caller, a revoked token, and an allowed caller.
5. Replace a record ID with one from another account. The response is 403 or 404, by the product rule, and nothing changes.
6. Check that responses do not contain protected fields.
7. Test pagination: the last page, an invalid cursor, and records added between pages.
8. Test a repeated request with the same idempotency key, and a stale `If-Match` version.
9. Test client timeouts, retries, and a failing provider with a fake server.
10. Test that error responses contain no internal details.
11. Test CORS, `Host`, and CSRF behavior.
12. Record the commands, the covered operations, the environment, the results, and the tested commit.
