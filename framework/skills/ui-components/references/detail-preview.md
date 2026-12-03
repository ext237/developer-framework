# Table with detail panel

**Goal:** the user selects a row and sees its details beside the table, without losing the table's place.

## Rules

1. The table and the panel use the same selected record ID.
2. Each row has a button or a link to show its details. Hover does not change the selection.
3. When the whole row is clickable too, links and buttons in the row still work.
4. Use `aria-pressed` on a row button, or `aria-current="true"` on the row, to show the selection. Do not use `aria-selected` on a native table row.
5. Give the panel a heading and a label, such as an `aside` with `aria-labelledby`.
6. When the user opens the panel from a button, move focus to the panel heading. When the selection changes in other ways, do not move focus.
7. Keep the table's sort, filters, scroll, and focus when the selection changes.
8. Show the selected record's data at once, or a loading state. Ignore a response for a record that is no longer selected.
9. When the panel can close, give it a Close button, and return focus to the row's button.
10. On narrow screens, put the panel under the table, or use a dialog.

## Layout

```css
.table-detail {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: var(--space-4);
}
@container (inline-size >= 64rem) {
    .table-detail { grid-template-columns: minmax(0, 1fr) minmax(18rem, 24rem); }
}
.table-detail__table { min-inline-size: 0; overflow: auto; }
.table-detail tr[aria-current="true"] { background: var(--color-selected); font-weight: var(--weight-bold); }
```

Put `container-type: inline-size` on the parent of `.table-detail`.
The new panel content can fade in with the page entrance in the `ui-motion` skill. Do not animate the table.

## Tests

1. Select five rows in two seconds. The panel shows the last selected record.
2. Make a slow response arrive after a new selection. The old record does not show.
3. Sort and filter. The selection and the panel stay correct.
4. Close the panel. Focus returns to the row's button.
5. At 320 CSS pixels, the panel is under the table, with no sideways page scroll.
