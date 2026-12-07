# Badge

**Goal:** a small dot or count shows that a control has something new. The control's accessible name includes it.

## Rules

1. Take the badge from the data, such as the unread count. One badge belongs to one control.
2. Add the meaning to the control's name: "Messages, 3 unread". Mark the visible badge `aria-hidden="true"`.
3. Do not use color only. A count is text. A dot needs the name text in rule 2.
4. Set a maximum display, such as "99+". The accessible name gives the real count.
5. The badge is not a separate control. Do not make it focusable or clickable.
6. Do not announce each change of position as a new message.
7. Show a badge only for something that needs the user's attention, such as unread items. Do not show a badge or a pulsing dot for a state that is always true.

## Position

| Layout | Position |
| --- | --- |
| Icon only, such as a collapsed sidebar | The icon's top corner, at the inline end. Inside the control, with no cover over the icon or focus outline. |
| Icon and label, such as an open sidebar | The inline end of the row, centered on the row |

```css
.badge-host { position: relative; }
.badge {
    position: absolute;
    inset-block-start: 0.25rem;
    inset-inline-end: 0.25rem;
    min-inline-size: 0.5rem;
    block-size: 0.5rem;
    border-radius: 999px;
    background: var(--color-accent);
    pointer-events: none;
}
.badge--count {
    min-inline-size: 1.25rem;
    block-size: 1.25rem;
    padding-inline: 0.25rem;
    color: var(--color-on-accent);
    font-size: 0.75rem;
    line-height: 1.25rem;
    text-align: center;
}
[data-expanded="true"] .badge {
    inset-block-start: 50%;
    inset-inline-end: var(--space-3);
    translate: 0 -50%;
}
```

Use logical properties, so the badge moves to the other side in a right-to-left page.

## Tests

1. A screen reader reads the count in the control's name.
2. Check the collapsed and open layouts, a large count, a long label, and a right-to-left page.
3. Open and collapse five times in two seconds. Only one badge shows at each time.
4. Each badge shows data that needs attention. No badge stays on for a state that is always true.
