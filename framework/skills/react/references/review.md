# React review checks

Run these with the checks in [security.md](security.md) and the `javascript` skill's review checks.

- Each component has one job, and its name says what it shows.
- Render is pure. No effect computes a value or handles an event.
- Each effect lists its dependencies and cleans up. The Hooks lint rules pass with no disabled rule.
- No prop is copied into state without a reason. No component is defined inside another.
- Lists have stable keys from the data.
- Each request result has a visible state. Success shows only after the server confirms it.
- Data loading uses the project's data cache or loader. Stale responses are ignored.
- Native elements are used for controls. Focus moves after dialogs and route changes.
- Memoization has a measurement behind it, or the React Compiler handles it.
- The project still has one design system, one dialog, one toast, and one data cache.
- Tests use roles and `user-event`. Lint, type check, tests, and axe ran. The results are recorded.
