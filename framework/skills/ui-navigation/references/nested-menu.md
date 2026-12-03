# Nested menu

**Goal:** a group of links opens and closes in place. The page stays current, and tree lines show which links belong to which group.

Files: [../assets/sidebar/](../assets/sidebar/). The groups and lines work outside a sidebar too.

## Groups

```html
<li>
    <button class="sidebar__disclosure" type="button" aria-expanded="false" aria-controls="group-reports">
        <span class="sidebar__label">Reports</span>
    </button>
    <div class="sidebar__region" id="group-reports" data-expanded="false" inert>
        <ul class="sidebar__sublist">…</ul>
    </div>
</li>
```

1. Use a `<button>` to open a group. When the group also has its own page, add a separate link beside the button.
2. Keep the group's `id` unique on the page.
3. Open the groups that hold the current page when the page loads.
4. Choose one behavior for the project: groups open independently, or one group at a time. Closing a group never changes the current page.
5. Set `inert` on a closed group, and remove it when the group opens. A closed group's links cannot get focus.
6. Before you close a group that has focus, move focus to its button.
7. Use `<details>` and `<summary>` instead when the design needs no animation and no separate state.

## Open and close animation

Animate the region's grid row from `0fr` to `1fr`. Do not guess a `max-height`.

```css
.sidebar__region {
    display: grid;
    grid-template-rows: 0fr;
    transition: grid-template-rows var(--motion-layout) var(--ease-standard);
}
.sidebar__region[data-expanded="true"] { grid-template-rows: 1fr; }
.sidebar__region > * { min-block-size: 0; overflow: hidden; }
```

1. Rotate the chevron icon 90 degrees when the group is open. Use an SVG icon, not a text character.
2. In a right-to-left page, the closed chevron points left.
3. Leave padding inside the region, so the clip does not cut off focus outlines.

## Tree lines

The lines are decoration. The nested lists carry the structure.

1. Draw the lines with `::before` on each `li` and on each row. Do not add elements for the lines.
2. Draw a vertical line through the siblings. Draw a short line from it to the middle of each row.
3. End the vertical line at the middle of the last row.
4. Use logical properties, such as `inset-inline-start`, so the lines turn around in right-to-left pages.
5. Give the lines `pointer-events: none`. Use `CanvasText` in forced colors.
6. The lines assume one row height. When labels wrap, align the line to the middle of the first line of text.
7. Removing the list style can remove the list role in Safari. Add `role="list"` to a styled `ul` when the list count matters.

## Tests

1. Open and close each group with Enter and Space. `aria-expanded` changes.
2. Tab through a closed group. Its links do not get focus.
3. Close a group while a link in it has focus. Focus moves to the group button.
4. Load a page inside a group. The group is open, and the link shows the current page.
5. Check the lines with long labels, at 200% zoom, and in a right-to-left page.
6. With reduced motion, the group opens at once.
