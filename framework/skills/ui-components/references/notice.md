# Notice box

**Goal:** the user sees the result of an action or a fact about the current task, understands it without color, and knows the next step.

Files: [../assets/notice/notice.css](../assets/notice/notice.css), [../assets/notice/notice.html](../assets/notice/notice.html), [../assets/notice/notice.js](../assets/notice/notice.js).

## When to use it

Use a notice for information about the current task. Put it next to the content it is about.
Do not use a notice for marketing messages or for each small change.

## Content

1. Put the result in the heading: "Entry could not be saved".
2. Put the next step in the message: "Check your connection, then try again."
3. Give the heading a level that fits the page outline.
4. Do not show the meaning with color or the icon only. The heading text must say it.

| Type | Use for | Example heading | Main action |
| --- | --- | --- | --- |
| Info | Context for the task | "Holiday hours" | Optional details link |
| Success | A completed action | "Directory entry saved" | Optional "View entry" |
| Warning | A risk before the user continues | "Changes are unsaved" | The safe action: "Save draft" |
| Error | A failure, and how to recover | "Entry could not be saved" | "Try again", when a retry is safe |
| Log | Events in time order, each with a time | "Import activity" | Controls for the whole log |

Keep an error notice on the page until the problem is fixed.
Do not let the user dismiss a notice that holds information they still need.

## Classes

| Class | Purpose |
| --- | --- |
| `.notice` | The box: grid, spacing, border, radius, and default colors |
| `.notice--info`, `--success`, `--warning`, `--error`, `--log` | The type. Use one per notice. |
| `.notice__header`, `__icon`, `__title` | The header row, an optional icon, and the visible heading |
| `.notice__content` | The message: paragraphs, lists, and links |
| `.notice__actions`, `__button`, `__button--primary` | The action row, a secondary action, and the main action |
| `.notice__close`, `__close-icon` | The dismiss button and its icon |
| `.notice__entries`, `__entry`, `__time` | The list of log events and their times |

## Sizes and colors

The `.notice` block sets each `--notice-*` property from the tokens. Each type changes only the properties that differ. Padding is block, then inline. The stripe is on the inline-start edge.

| Type | Padding | Stripe | Radius | Row gap | Title / body | Icon | Background / accent tokens |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Info | `--space-4` | `--space-1` | `--radius-lg` | `--space-2` | `--text-lg` / `--text-md` | 1.125em | `--color-info-surface` / `--color-info-ink` |
| Success | `--space-3` `--space-4` | 0.1875rem | `--radius-lg` | 0.375rem | `--text-md` / `--text-md` | 1.125em | `--color-success-surface` / `--color-success-ink` |
| Warning | `--space-4` 1.25rem | 0.3125rem | `--radius-lg` | 0.625rem | `--text-lg` / `--text-md` | 1.25em | `--color-warning-surface` / `--color-warning-ink` |
| Error | 1.25rem | 0.375rem | `--radius-lg` | `--space-3` | `--text-xl` / `--text-md` | 1.375em | `--color-danger-surface` / `--color-danger-ink` |
| Log | `--space-3` | 0.125rem | `--radius-sm` | `--space-1` | `--text-md` / 0.9375rem | 1em | `--color-neutral-surface` / `--color-neutral-ink` |

1. The colors come from the status surface tokens in the `css` skill's tokens template. The tokens change with the theme, so the notice needs no dark theme rules.
2. Body text uses `--color-text`. Each accent has a contrast of 7:1 or more on its background, in both themes.
3. Titles use weight 700 and line height 1.3. Body text uses line height 1.5.
4. Each close button keeps a `--target-min` square target and an `--icon-size-lg` icon, also in the log type.

## Markup

Follow the examples in [../assets/notice/notice.html](../assets/notice/notice.html).

1. Give each notice title a unique `id`. Point `aria-labelledby` on the `section` to it.
2. Mark icons `aria-hidden="true"`. The heading carries the meaning.
3. Give the close button a name that says what it closes: `aria-label="Dismiss saved confirmation"`.
4. Set the close button's `data-focus-return` to the `id` of a focusable element after the notice, such as the next heading.
5. Load [../assets/notice/notice.js](../assets/notice/notice.js) once per page. It hides the notice and moves focus to that element.
6. In WordPress, enqueue the script once, and make each visible string and each `aria-label` translatable.

## Notices that appear after an action

1. For a routine result, such as a save, put an empty element with `role="status"` in the page when it loads. After the action, put the result text into it. The screen reader says it without moving focus.
2. Use `role="alert"` only for an urgent message, such as a failed save that can lose work. Put the role on the message text, not on the close button or the actions.
3. Announce each message once. If the visible notice is the live region, do not add a second one.
4. For a live activity log, use `role="log"` and add new entries at the end. For a static history, use a plain list.

## Tests

1. Check each type at 320 CSS pixels wide, with long translated labels.
2. Check each type at 200% zoom.
3. Use a keyboard only: reach each action and the close button, and check where focus goes after dismissal.
4. With a screen reader, test one routine result (`role="status"`) and one urgent error (`role="alert"`).
5. Run axe on a page that shows all five types.
