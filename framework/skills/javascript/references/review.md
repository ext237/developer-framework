# JavaScript review checks

Run these alongside the security checks in [security.md](security.md).
If a framework skill is in use, also run its review checks, and accept its documented replacements.

- Functions follow the `code-design` skill. Security-sensitive logic is in its own named function.
- The structure checker reports no unresolved REVIEW items, and each `structure-reviewed:` reason is convincing.
- No `var`, no `==`, and no unhandled promise.
- Untrusted data is validated before use. TypeScript code uses `unknown`, not `any` or `as`, at boundaries.
- Each request handles loading, error, denied, and network failure, and checks `response.ok`.
- Listeners, timers, and observers are removed with their part of the page.
- Partial updates keep focus, typed values, and history.
- No new package or third-party script without approval. No library for a task the platform does.
- Exported functions have accurate JSDoc or TSDoc comments.
- No lint rule is disabled without a reason on the same line.
- The formatter, the linter, the type check, the structure checker, and the tests ran. Commands and exit codes are recorded.
