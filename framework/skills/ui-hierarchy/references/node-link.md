# Node-link trees

**Goal:** nodes and lines show which record belongs to which parent. The layout fits the shape of the data.

## Choose the layout

| Layout | Use when | Avoid when |
| --- | --- | --- |
| Tree with cards, left to right or top to bottom | Each node needs a card with details | The tree is very wide |
| Dendrogram: dots and labels, left to right | The tree is deep or wide, and labels are short | Each node needs details |
| Radial tree: root in the middle | Many branches, for an overview | Labels are long, or users compare values |

The data model is the same for each layout. Only the position math changes.

## Positions

1. Place leaves first, in depth-first order: `y = padding + leafIndex * leafGap`.
2. Place each parent at the middle of its first and last child.
3. Depth-aligned layout: `x = padding + depth * levelGap`. Use this one for most interfaces.
4. Leaf-aligned layout (a cluster): all leaves share the last column. Horizontal distance then does not show depth.
5. Radial layout: convert each position to an angle and a radius. `x = cx + r * cos(angle)`, `y = cy + r * sin(angle)`. Keep labels upright.
6. Reserve space for the measured labels before you set the canvas size.
7. For cards of different heights, measure each card, and give each subtree a box that does not overlap.
8. Use a layout library only with the project owner's approval. CSS and SVG draw the result.

## Lines

Draw lines in one SVG layer behind the nodes, in the same coordinates.
For a left-to-right link from (sx, sy) to (tx, ty), with `m = (sx + tx) / 2`:

```text
M sx sy C m sy, m ty, tx ty
```

For top to bottom, swap the axes. For a radial tree, use the middle radius at the parent's angle and at the child's angle as the control points.

1. Draw lines once for each layout change, not on each animation frame.
2. Give lines `pointer-events: none`. Keep them lighter than the labels.
3. Do not show ports or handles unless the user can edit links.
4. When a line style has a meaning, such as dashed, add a legend.

## Interface

```css
.tree-view {
  max-inline-size: 100%;
  max-block-size: 70vh;
  overflow: auto;
  border: 1px solid var(--color-border);
}
.tree-view__svg { display: block; inline-size: var(--diagram-width); block-size: var(--diagram-height); }
.tree-view__link { fill: none; stroke: var(--color-border); stroke-width: 1.5; }
.tree-view__node[data-selected] circle { stroke: var(--color-focus); stroke-width: 3; }

@media (forced-colors: active) {
  .tree-view__link { stroke: CanvasText; }
}
```

1. Put the diagram in a labeled scroll region. Set the SVG size from the layout, not from the screen.
2. Give buttons for zoom in, zoom out, reset, and fit. "Fit" is a temporary view, not the default.
3. Put actions on nodes as HTML buttons over the SVG, or in the equivalent tree table.
4. When a node opens, compute the layout again. Keep the selected ID and the focus.
5. Show a details panel for the selected node, with its path from the root.

## Tests

1. Each line joins the correct parent and child. Compare with the data.
2. Long labels do not overlap other nodes or lines.
3. Scroll in both directions. The last labels are visible.
4. Use zoom and reset with a keyboard.
5. Select a node in the equivalent list. The diagram shows the same selection.
