# Tree table

**Goal:** the user browses a deep hierarchy in compact rows, with columns of details, and the indent shows each row's level.

## Choose the model

| Need | Model | Keyboard |
| --- | --- | --- |
| Rows with columns, read-only, with buttons to open rows | Native `<table>` with disclosure buttons | Tab moves between buttons and links |
| One column, many levels, arrow keys | ARIA `tree`, `treeitem`, `group` | The full tree keyboard model below |
| Many columns, arrow keys between cells | ARIA `treegrid` | The full treegrid keyboard model |

Start with the native table. Use `tree` or `treegrid` only when users need arrow-key movement, and build the full model.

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

## Tree keyboard model

| Key | Action |
| --- | --- |
| Down, Up | Move to the next or previous visible item |
| Right | Open a closed parent. On an open parent, move to its first child. |
| Left | Close an open parent. On a child, move to its parent. |
| Home, End | Move to the first or last visible item |
| Enter, Space | Activate or select the item |
| A letter | Move to the next item that starts with that letter |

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
5. For a `tree`, test each key in the table above.
