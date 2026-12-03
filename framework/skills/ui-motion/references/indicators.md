# Moving indicators

**Goal:** one shape moves to the hovered, selected, or current item, so the user sees the change. The real state is on the item, not on the shape.

## Choose the indicator

| Indicator | Follows | Example |
| --- | --- | --- |
| Hover indicator | The row under the pointer | A sidebar list |
| Selection indicator | The current or selected item | The current page in a navigation rail, joined to the rail |
| Underline | The selected tab | Tabs. See the tabs reference in the `ui-components` skill. |

Use one indicator element, with `aria-hidden="true"`, in a positioned container.

## Steps

1. Set the real state on the item first: `aria-current="page"`, `aria-selected="true"`, or the hovered row.
2. Measure the item's position and size relative to the container. Include the container's scroll offset.
3. Set the position and size as custom properties on the container. CSS moves the shape.
4. Measure again when the layout changes: resize, font load, zoom, scroll, or a sidebar that opens.
5. On the first show, put the shape at its target. Do not slide it in from another place.
6. Until the first measurement, show a static style on the item, such as a border.

```js
/** Moves the indicator in a container to the bounds of one item. */
function moveIndicator(container, item) {
    const box = container.getBoundingClientRect();
    const rect = item.getBoundingClientRect();
    container.style.setProperty("--indicator-y", `${rect.top - box.top + container.scrollTop}px`);
    container.style.setProperty("--indicator-size", `${rect.height}px`);
    container.dataset.indicatorReady = "true";
}
```

```css
.indicator-track { position: relative; isolation: isolate; }
.indicator {
    position: absolute;
    inset-block-start: 0;
    inset-inline: 0;
    z-index: -1;
    block-size: var(--indicator-size, 2.75rem);
    translate: 0 var(--indicator-y, 0);
    background: var(--color-hover, rgb(128 128 128 / 18%));
    pointer-events: none;
    transition:
        translate var(--motion-enter) var(--ease-out),
        block-size var(--motion-enter) var(--ease-out);
}
.indicator-track:not([data-indicator-ready]) .indicator { display: none; }
```

## Hover indicator

1. Call `moveIndicator` on `pointerenter` for each row. Hide the shape on `pointerleave` for the whole list.
2. Use it only when `matchMedia("(hover: hover)")` matches.
3. Keep the keyboard focus outline on the row. The shape does not follow focus.

## Selection indicator

1. Call `moveIndicator` when the selection changes, and on load.
2. Use `--motion-layout` and `--ease-standard` for the move.
3. To join the shape to a rail, use the rail's background color and no gap at the joined edge.
4. With a `ResizeObserver` on the container, measure again when its size changes.

## Tests

1. Move across rows next to each other, rows far apart, and rows of different heights.
2. Move the pointer across three rows and back in one second. The shape turns from its current position.
3. Scroll, resize, and zoom to 200%. The shape stays on its item.
4. Select with the keyboard. The shape follows the selection, and the focus outline stays visible.
5. With reduced motion, the shape jumps to its target.
