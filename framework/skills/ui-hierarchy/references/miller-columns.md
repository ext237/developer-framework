# Miller columns

**Goal:** the user goes down one path, one column for each level, and sees the other choices at each level.

## Rules

1. Keep the current path as a list of IDs from the root to the selected node.
2. When the user selects an item in a column, replace each column after it with the item's children. Remove the old columns at once.
3. Give each column a heading with its parent's name. Use a list of buttons or links in each column.
4. Keep selecting a branch separate from opening a leaf. A leaf can open a detail panel.
5. Show a chevron or text on items that have children. Show loading, empty, and error states in the column.
6. Ignore a response that arrives after the user selected another item.
7. Scroll the new column into view after the user selects an item. Do not move focus on hover.
8. Use `listbox` only when you build its full keyboard model. Do not put buttons inside listbox options.

## Narrow screens

Show one column at a time, with a breadcrumb and a Back button. Do not make swipe the only way to go back.

## Layout

```css
.columns-browser {
    display: grid;
    grid-auto-flow: column;
    grid-auto-columns: 15rem;
    overflow-x: auto;
}
.columns-browser__column {
    min-inline-size: 0;
    max-block-size: 32rem;
    overflow-y: auto;
    border-inline-end: 1px solid var(--color-border);
}
.columns-browser__item[aria-current="true"] { background: var(--color-selected); font-weight: var(--weight-bold); }
```

A new column can fade in with the entrance in the `ui-motion` skill. Do not animate the other columns.

## Tests

1. Select an item, then select an item in an earlier column. The later columns change at once.
2. Make a slow response arrive after a new selection. The old data does not show.
3. Use only a keyboard. Move between columns and back.
4. At 320 CSS pixels, the one-column view and the breadcrumb work.
