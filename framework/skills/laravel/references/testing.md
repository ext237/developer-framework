# Laravel testing

The `php` skill's `references/testing.md` applies. This file adds the Laravel rules.

1. Put tests of one class in `tests/Unit/`. Put tests that send requests in `tests/Feature/`.
2. Test each policy with an allowed user, a denied user, and a user from another team or tenant.
3. Test each form request with missing, malformed, oversized, and extra fields.
4. Send a request that changes a protected field, such as `owner_id`. The value does not change.
5. Test CSRF and session behavior on web forms.
6. Test jobs for retries and duplicates. Assert that the second run does not repeat the effect.
7. Use `RefreshDatabase` with the production database engine in CI. SQLite alone is not enough.
8. Run each migration on an empty database and on a copy of the earlier schema.
9. Fake mail, notifications, events, and queues only in tests that do not test them.
10. Run Pint, Larastan, and the tests. Record the commands, results, and tested commit.
