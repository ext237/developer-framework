# Accessibility

**Goal:** a person who uses a keyboard, a screen reader, zoom, or voice control can do each task on the page.

Target: WCAG 2.2 level AA. Test with the `web-testing` skill's `references/accessibility.md`.

## Structure

1. Add a "Skip to main content" link as the first focusable element.
2. Use landmarks: `header`, `nav`, `main`, and `footer`. Give each `nav` a name when a page has two: `aria-label="Main"`.
3. Give each page a unique `<title>` that starts with the page name.
4. Keep the HTML order the same as the visual order.
5. Give data tables `<th>` cells with `scope`, and a `<caption>`. Do not use tables for layout.

## Keyboard and focus

1. Each action must work with a keyboard: Tab, Shift-Tab, Enter, Space, Escape, and the arrow keys for menus and tabs.
2. Do not use a positive `tabindex`. Use `tabindex="0"` only on custom controls, and `-1` only for elements that receive focus from code.
3. Keep the focus visible. A sticky header or a cookie banner must not cover the focused element.
4. When content opens, move focus into it. When it closes, return focus to the control that opened it.
5. Every action that needs a drag must also work with a single click or tap.

## Dialogs

1. Use the `<dialog>` element. Open a modal dialog with `showModal()`.
2. Give the dialog a name with `aria-labelledby` that points to its heading.
3. Close it with Escape and with a visible close button.
4. Return focus to the control that opened it.

## Names, roles, and states

1. Give each control a name that a screen reader can read. An icon-only button needs `aria-label` or hidden text.
2. Make the accessible name start with the visible label text, so voice control users can say it.
3. Show the state of toggles with `aria-expanded`, `aria-pressed`, or `aria-selected`.
4. Announce changes that happen without a page load with a live region: `role="status"` for messages, `role="alert"` for errors.
5. Do not add ARIA roles to native elements that already have them, such as `role="button"` on `<button>`.

## Visual

1. Contrast: 4.5:1 for normal text, 3:1 for large text, icons, and control borders.
2. Do not show information with color only. Add text or an icon.
3. Make click targets at least 24 by 24 CSS pixels.
4. Content must work at 200% zoom and at 320 CSS pixels wide, without sideways scrolling.
5. Do not use images of text.

## Media and time

1. Give videos captions. Give audio a transcript.
2. Do not play media with sound automatically.
3. Give the user a way to stop, pause, or extend any time limit or moving content.

## Help and sign-in (WCAG 2.2)

1. Put help links and contact details in the same place on each page.
2. Do not ask the user to type the same information twice in one process. Fill it in, or let them select it.
3. Do not block paste in password fields. Do not require a puzzle to sign in, unless another method exists.
