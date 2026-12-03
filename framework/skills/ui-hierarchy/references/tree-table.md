# Tree table

**Goal:** the user browses a deep hierarchy in compact rows, with columns of details, and the indent shows each row's level.

## Choose the model

| Need | Model | Keyboard |
| --- | --- | --- |
| Rows with columns, read-only, with buttons to open rows | Native `<table>` with disclosure buttons | Tab moves between buttons and links |
| Rows with columns, like folders or task groups, with arrow keys | ARIA `treegrid` | The tree grid asset below |
| One column, many levels, arrow keys | ARIA `tree`, `treeitem`, `group` | The tree keyboard model below |

Use the native table for a short, read-only list. Use the tree grid asset when users work in the rows, as in a file manager or a task list.

## Native table

```html
<tr class="tree-row" data-depth="1">
    <th class="tree-row__name" scope="row">
        <button type="button" class="tree-row__toggle" aria-expanded="false" aria-label="Open Leases">
            <svg class="tree-row__chevron" aria-hidden="true">…</svg>
        </button>
        <span class="tree-row__label">Leases</span>
    </th>
    <td>12 files</td>
</tr>
```

```css
.tree-row__name {
    display: flex;
    gap: var(--space-2);
    align-items: center;
    min-block-size: var(--target-min);
    padding-inline-start: calc(var(--space-2) + var(--depth, 0) * 1.25rem);
}
.tree-row__toggle,
.tree-row__slot { flex: 0 0 1.25rem; }
.tree-row__chevron { transition: rotate var(--motion-fast) var(--ease-standard); }
.tree-row__chevron:dir(rtl) { rotate: 180deg; }
[aria-expanded="true"] > .tree-row__chevron { rotate: 90deg; }
.tree-row[data-selected] { background: var(--color-selected); font-weight: var(--weight-bold); }
```

1. Show rows in depth-first order. Take the depth from the data, not from the row above.
2. Set `--depth` from `data-depth` with JavaScript, or with an inline style when the project allows it.
3. Give a leaf row an empty slot as wide as the button. Labels at one level then line up.
4. Indent the name column only. Other columns stay in line.
5. Put the button's state in `aria-expanded`. Give the button a name that includes the row label.
6. Show the selection across the full row. A selected row overrides a striped row.
7. When a row closes and focus is in a child row, move focus to the row's button first.

## Tree grid asset

Start from [../assets/treegrid/treegrid.html](../assets/treegrid/treegrid.html), [treegrid.css](../assets/treegrid/treegrid.css), and [treegrid.js](../assets/treegrid/treegrid.js).

1. Give each row `aria-level`. Give each parent row `aria-expanded`. Put rows in depth-first order.
2. The script sets the position, the set size, the indent, the hidden rows, and the tab stop.
3. When a user presses Enter on a leaf row, the row sends a `treegrid-open` event. Open the record from it.
4. Put a link or a button in a cell only when the cell has one action. The cell's focus then goes to that control.
5. The wrapper scrolls sideways on a narrow screen. Keep the name column first.

| Key | On a row | On a cell |
| --- | --- | --- |
| Down, Up | Next or previous visible row | The cell in the same column, one row down or up |
| Right | Open a closed row. On an open row or a leaf, go to the first cell. | Next cell |
| Left | Close an open row. On a closed row or a leaf, go to the parent row. | Previous cell. From the first cell, go to the row. |
| Home, End | First or last visible row | First or last cell in the row |
| Control+Home, Control+End | First or last visible row | The same column in the first or last visible row |
| Enter | Open or close a parent row. On a leaf, send `treegrid-open`. | None |

In a right-to-left page, Left and Right change places. The grid has one tab stop.

## Tree keyboard model

Use this model for a one-column `tree`. There is no asset.

| Key | Action |
| --- | --- |
| Down, Up | Move to the next or previous visible item |
| Right | Open a closed parent. On an open parent, move to its first child. |
| Left | Close an open parent. On a child, move to its parent. |
| Home, End | Move to the first or last visible item |
| Enter, Space | Activate or select the item |

Use one tab stop for the tree, with a roving `tabindex`. Set `aria-level`, `aria-setsize`, and `aria-posinset` when not all items are in the DOM.

## Sort and filter

1. Sort siblings inside each parent. A child stays under its parent.
2. For a filter, decide if the parents of a match stay visible. Show them, so the path is clear.
3. With many rows, load children when a row opens. With virtual rows, keep the level, position, and set size correct.

## Tests

1. Open and close rows with a pointer and a keyboard. The indent and the order stay correct.
2. Close a row while focus is in a child. Focus moves to the row's button.
3. Sort a column. Each child stays under its parent.
4. With a screen reader, each button reads its row label and its state.
5. For a tree grid, test each key in the asset's table, in both reading directions.
6. Close a parent row while focus is in a child row. Focus moves to the parent row.
