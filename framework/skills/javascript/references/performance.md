# JavaScript performance

**Goal:** the page responds to each click and key press without a delay that the user can see.

Measure before you change code for speed. Use the `web-testing` skill's `references/performance.md` for Lighthouse.

1. Do not add a library for a small task that the platform does, such as dates, requests, or deep copies.
2. Load the code for an optional feature only when the user opens it.
3. Do not ship the same library twice in different bundles.
4. Split a task that takes more than 50 ms on the main thread. Long tasks delay the next click.
5. Debounce input handlers that start a request or a large update.
6. Do not read layout values between DOM writes in a loop.
7. Remove listeners and timers when their part of the page is removed. Leaks slow the page over time.
8. Use event delegation for long lists.
9. Record the bundle size before and after a change that adds code or a package.
10. Do not claim a speed gain without a repeatable measurement.
