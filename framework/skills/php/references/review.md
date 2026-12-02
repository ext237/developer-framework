# PHP review checks

Run these alongside the security checks in [security.md](security.md).
If a framework skill is in use, also run its review checks, and accept its documented overrides.

- Functions follow the `code-design` skill. Security-sensitive logic is in its own named function (hard rule).
- The structure checker reports no unresolved REVIEW items, and each `structure-reviewed:` reason is convincing.
- Parameters and returns have native types, except where a framework override requires otherwise (and the value is validated).
- Closed value sets use enums or validated types, not loose strings.
- Transport code and domain rules are separate; no domain rule is copied in two places.
- Expected failures use typed exceptions; nothing is silently caught and ignored.
- No queries or remote calls inside loops where a batch would work.
- PHPDoc is present, accurate, and explains intent rather than repeating the code.
- No broad suppressions (`@`, blanket `phpcs:ignore`, analyzer baselines) without a stated reason.
- No new Composer package without approval.
- The formatter, static analyzer, structure checker, and tests ran. Commands and exit codes are recorded.
