# Testing

1. Unit-test domain decisions, boundaries, defaults, and failure cases.
2. Integration-test database, authentication, and authorization boundaries.
3. Test each protected operation with an allowed actor and a denied actor.
4. Test tampered forms, hidden fields, and direct record IDs with a denied actor.
5. Test malformed, oversized, and unexpected input values.
6. Test that output containing `<script>` text is encoded.
7. Test that exceptions map to safe responses without diagnostic details.
8. Test stale versions, duplicate submits, and race conditions when an operation uses versions or locking.
9. Test cache invalidation when the change adds caching.
10. Use PHPUnit unless the project or framework uses another runner.
11. Run the formatter and static analyzer in check mode alongside the tests.
12. Record the commands, exit codes, test counts, PHP version, and tested commit.
