# Treemap

**Goal:** each rectangle's area is in proportion to its value, inside its parent's rectangle, so the user sees which parts are largest.

Use a treemap only when each leaf has a value of 0 or more that can be added up, such as file size or spending.

## Data

1. Give the metric, the unit, the period, and how values add up.
2. Count each value once. When a parent has its own value, show it as a separate child.
3. Show zero, missing, and excluded values in a note. Do not give them a minimum area.
4. Do not use a treemap for negative values or for values in different units.

## Layout

1. Compute the rectangles with `treemap()` from `d3-hierarchy`, with the squarified tiling. CSS Grid does not give correct areas.
2. Call `root.sum()` on the values before the layout. Each node then gets `x0`, `y0`, `x1`, and `y1`.
3. Keep each child inside its parent. Padding and gaps reduce the visible area. Say so in the notes.
4. Sort in a fixed order, so the layout does not jump on each update.

```css
.treemap { position: relative; inline-size: 100%; block-size: 24rem; }
.treemap__cell {
    position: absolute;
    box-sizing: border-box;
    overflow: hidden;
    padding: var(--space-1);
    border: 1px solid var(--color-background);
    background: var(--cell-color);
}
.treemap__cell:focus-visible { outline: var(--focus-ring); outline-offset: -2px; }
```

Set `left`, `top`, `width`, and `height` on each cell from the layout.

## Labels and color

1. Show the name and the value in each cell that has space. Show small cells in the table.
2. Color can show a group or a second value. Add a legend, and do not use color alone.
3. Give each cell's text a contrast of 4.5:1 or more on its color.

## Interface

1. When a cell opens a group, show a breadcrumb and a Reset button. Update the total and the scope.
2. Give a table of each value, with the same drill-down actions.
3. Tooltips only repeat the cell's information.

## Tests

1. Each cell's area divided by the total area equals its value divided by the total.
2. Cells do not overlap. Each child is inside its parent.
3. Zero and missing values are in the note, not in the map.
4. Open a group and go back with a keyboard.
