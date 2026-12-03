# React accessibility

The `html` skill holds the accessibility rules for markup. This file adds the rules that React changes.

1. Render native elements first. A `<div onClick>` is not a button.
2. Give each control a visible label. Connect labels with `htmlFor` and `useId()`, not hard-coded IDs.
3. Move focus with a ref only after a user action. Examples: open a dialog, show an error summary, or change the route.
4. Use `<dialog>` with `showModal()`, or the project's tested dialog. Return focus to the opener when it closes.
5. Announce results that appear without a page load, such as "Saved". Use a live region that is in the DOM before the message.
6. After a client-side route change, move focus to the new page heading, and update `document.title`.
7. Keep the DOM order the same as the visual order.
8. Do not add ARIA that a native element already gives.
9. Do not show protected data in DOM attributes, `aria-label` text, or hidden elements.
10. Respect `prefers-reduced-motion` in animation libraries. Follow the `ui-motion` skill.

## Tests

1. Find elements by role and name in tests: `getByRole("button", { name: "Save" })`. A failure points to an accessibility defect.
2. Drive tests with `user-event`, not `fireEvent`. It types and tabs like a person.
3. Run axe on each screen. Also test with a keyboard and a screen reader. A scan alone does not prove compliance.
