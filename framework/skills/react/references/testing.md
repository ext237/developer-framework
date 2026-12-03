# React testing

The `javascript` skill's `references/testing.md` applies. This file adds the React rules.

1. Test what the user sees and does, with React Testing Library and `user-event`. Do not test component internals or state values.
2. Find elements by role and accessible name.
3. Test each state: loading, empty, error, denied, conflict, and success.
4. Test keyboard use and focus changes. Open and close a dialog, submit a form with Enter, and move between fields with Tab.
5. Test that a failed save keeps the user's input.
6. Test that a stale response does not replace a newer one.
7. Mock the network at the request level, such as with Mock Service Worker. Do not mock the data hook.
8. Run important flows in a real browser with Playwright. Use the `web-testing` skill.
9. Run axe in component tests and in browser tests.
10. Record the commands, results, browsers, and tested commit.
