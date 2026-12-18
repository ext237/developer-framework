# Hover feedback

**Goal:** the pointer shows which control it is on. The control does not move, and keyboard users get the same information from focus.

## Choose the effect

| Effect | Use for |
| --- | --- |
| Bubble | Icon buttons. A round background shows behind the icon. |
| Enlarge | An icon in a fixed button. The icon grows a little. |
| Highlight bar | Full-width rows in a menu or a list |
| Sliding indicator | A group of rows where one shape follows the pointer. See [indicators.md](indicators.md). |

Use the project's **Hover on an icon button** and **Hover on a row** in `docs/project/patterns.md`. Use one hover effect for each control. Do not combine the highlight bar and the sliding indicator.

## Shared rules

1. Put hover styles in `@media (hover: hover)`. Touch screens do not get a hover state that stays after a tap.
2. Do not apply hover to a disabled control: `:not(:disabled, [aria-disabled="true"])`.
3. Keep the visible focus outline. Hover does not replace it.
4. Make hover and selected look different. When both apply, use a third, stronger style.
5. Keep the control's size, position, and hit area the same.
6. Check the contrast of the hover background against the text.

## Bubble

```css
.bubble { position: relative; isolation: isolate; }
.bubble::before {
    content: "";
    position: absolute;
    inset: 2px;
    z-index: -1;
    border-radius: 50%;
    background: var(--color-hover);
    opacity: 0;
    pointer-events: none;
    transition: opacity var(--motion-fast) var(--ease-standard);
}
@media (hover: hover) {
    .bubble:not(:disabled, [aria-disabled="true"]):hover::before { opacity: 1; }
}
```

## Enlarge

Scale the icon inside the button, not the button.

```css
.enlarge__icon {
    display: inline-block;
    transition: scale var(--motion-fast) var(--ease-out);
}
@media (hover: hover) {
    .enlarge:not(:disabled, [aria-disabled="true"]):hover .enlarge__icon { scale: var(--hover-scale); }
}
```

Do not scale text when it can get cut off. Do not animate `font-size`, `width`, or `height`.

## Highlight bar

```css
.row-link {
    border-radius: var(--radius-sm);
    transition: background-color var(--motion-fast) var(--ease-standard);
}
@media (hover: hover) {
    .row-link:hover { background-color: var(--color-hover); }
    .row-link[aria-current="page"]:hover { background-color: var(--color-selected-hover); }
}
```

## Tests

1. Move the pointer in and out, in 0.1 seconds and in 2 seconds. Nothing around the control moves.
2. Tab to each control. The focus outline shows, with or without hover.
3. Tap on a touch screen. No hover style stays after the tap.
4. Check disabled and selected controls. Hover does not change them in a misleading way.
5. With reduced motion, the hover style changes at once.
