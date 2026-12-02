# Typography

**Goal:** text that each reader can read at their own font size, with one type scale across the site.

These values are starting points for a content or marketing site. Change them in `tokens.css`, not in each rule.

## Units

| Use | Unit | Why |
| --- | --- | --- |
| Font sizes, shared spacing, control sizes | `rem` | The design follows the reader's font size setting. |
| Letter spacing, icons beside text | `em` | They follow the size of the text next to them. |
| Line height | No unit, such as `1.5` | Each child element calculates it from its own font size. |
| Reading width | `ch`, such as `max-inline-size: 65ch` | Lines stay a readable length. The real count depends on the font. |
| Thin borders, focus outlines | `px` | A 1px line must stay thin at each font size. |

Do not set the root font size in pixels. Leave it at the browser default, or set it to `100%`.
At a 16px browser default, 1rem is 16px. When a reader sets 20px, 1rem becomes 20px.

## Fonts

1. Use one font family. Add a second only when headings need a different brand voice. Fallback fonts do not count.
2. Start with two weights: regular (400) and bold (700). Add a medium or semibold weight only for a named role.
3. Follow [performance.md](performance.md) to load fonts.

## Type scale

Use seven sizes: 0.875, 1, 1.125, 1.25, 1.5, 2, and 2.5rem.

| Text | Size | Line height |
| --- | --- | --- |
| Captions, secondary labels | 0.875rem | 1.5 |
| Body text | 1rem | 1.5 to 1.65 |
| Long articles | 1.125rem | 1.5 to 1.65 |

Keep body text and control text the same size on each screen width.

## Headings

`assets/base-template.css` applies these values to each `h1` to `h6` with the lowest priority. Any class overrides them.

| Element | Wide screen | Narrow screen | Line height | Space above | Space below |
| --- | ---: | ---: | ---: | ---: | ---: |
| h1 | 2.5rem | 2rem | 1.15 | 0 at page start | 1rem |
| h2 | 2rem | 1.5rem | 1.2 | 2.5rem | 0.75rem |
| h3 | 1.5rem | 1.25rem | 1.25 | 2rem | 0.5rem |
| h4 | 1.25rem | 1.125rem | 1.3 | 1.5rem | 0.5rem |
| h5 | 1.125rem | 1rem | 1.4 | 1.5rem | 0.5rem |
| h6 | 1rem | 1rem | 1.4 | 1.5rem | 0.5rem |

1. Choose the heading level for the document structure. Use a class, such as `.title-sm`, to change only its look.
2. When two levels look the same at one size, use weight to show the difference.
3. Give a heading more space above than below, so it groups with the text it introduces.
4. Remove the top margin of the first heading in a container.
5. When two headings follow each other, use the smaller space between them.
6. Set each space once. Do not let a paragraph margin and a layout `gap` add together.
7. A card or a dialog that uses `gap` sets its heading and paragraph margins to zero with its own class.

## Fluid headings

A heading can grow with the screen width:

```css
h1 { font-size: clamp(2rem, calc(1.75rem + 1vw), 2.5rem); }
```

1. Keep a `rem` part in the middle value. A `vw` value alone does not follow the reader's font size.
2. Test at 200% zoom and with a larger browser font. The heading must grow.
3. If the heading does not grow with zoom, reduce the `vw` part, or use a fixed `rem` size.

## Letter spacing

| Text | Start with |
| --- | --- |
| Body, captions, buttons, headings below 2rem | `normal` |
| Headings 2rem and larger | `normal`. Try `-0.01em` if the font looks loose. |
| Short uppercase labels in Latin script | `0.04em`. Check the smallest size in use. |

Letter spacing depends on the font, the case, and the script.
Test it with a real two-line heading and the longest button label. Apply it only to the text role and script that you tested.

## Text spacing test

Readers can override text spacing with browser tools. The page must still work with all of these together:

- Line height 1.5 times the font size.
- Paragraph spacing 2 times the font size.
- Letter spacing 0.12 times the font size.
- Word spacing 0.16 times the font size.

Do not set a fixed `height` on boxes that contain text. Use `min-block-size`.
