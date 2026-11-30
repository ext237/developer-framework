---
name: ui-hierarchy-horizontal-dendrogram
description: Display a compact left-to-right hierarchy with labeled circular nodes, curved branches, and a scrollable canvas for architecture and data inspection. Use primarily for interactive web interfaces.
---

# Horizontal hierarchy dendrogram

## Scope and design intent

Use this independently selectable node-link variation to inspect deep or broad hierarchies without the visual weight of rectangular cards. It is useful for object types, record ownership, category hierarchies, schema containment, and other genuine parent-child structures. Keep the root at the leading edge and let the diagram extend horizontally as depth increases.

A dendrogram or cluster layout aligns terminal leaves at the far edge. A depth-aligned tree places each node according to its actual depth. Both can use this visual treatment; choose the layout explicitly. Do not imply that horizontal distance represents similarity, time, or another quantity unless the diagram has a defined quantitative scale.

Use only for an approved component. Follow installed accessibility, security, and coding standards. Do not automatically install another skill or introduce a dependency.

## Reference observation

The supplied screenshot shows three horizontally separated levels: a root labeled (All), two country nodes, and a column of person nodes. Small dark blue circles indicate nodes. Thin pale blue curved links connect each parent to its children. Internal labels sit above their circles; most terminal labels sit beside their circles. The example uses whitespace rather than cards, borders, or background bands. The image does not establish scroll, zoom, selection, expansion, or keyboard behavior; those are proposed interactive options.

## Layout procedure

1. Accept stable node IDs, parent IDs, display labels and deterministic sibling order. Validate roots, missing parents, cycles and multiple parents. Treat a forest explicitly. For database architecture, show a true containment or ownership hierarchy; use a directed graph or entity-relationship diagram for arbitrary foreign-key dependencies, many-to-many relationships or cycles. Never discard or duplicate relationships silently to make a graph fit a tree.
2. Allocate vertical positions to terminal nodes in depth-first sibling order. For a simple fixed-spacing layout, assign each leaf a y-coordinate of top padding plus its zero-based leaf index times the leaf gap. Place each internal node at the midpoint between its first and last direct children's y-coordinates. Treat a collapsed branch as a visible leaf and identify it as collapsed. Add spacing between sibling subtrees when useful.
3. For depth-aligned mode, set each x-coordinate to leading padding plus actual depth times level gap. For leaf-aligned mode, compute cluster positions from the selected layout algorithm so terminal nodes share a trailing column; internal nodes must remain between ancestors and children. Do not use leaf-aligned horizontal distance as a depth measurement. Prefer depth-aligned mode for architecture inspection.
4. Render SVG links behind nodes using the same coordinates. For a horizontal parent at (sx,sy) and child at (tx,ty), use midpoint m=(sx+tx)/2 and path M sx sy C m sy, m ty, tx ty. Join links to the center of each circular node and draw the node over the endpoint. Keep the links thin and visually secondary to labels.
5. Place internal labels above their dots, with center alignment, and terminal labels beside their dots, with start alignment. Reserve actual measured label space, including the trailing labels, before computing the canvas dimensions. If a label collides with a neighboring node or link, increase spacing or change its label placement. Do not shrink all text to fit. Use wrapping or an approved abbreviation with a readable full-label alternative.
6. Keep node size constant unless it encodes a declared metric. Use text or a legend to distinguish object types or selected state. Do not rely on blue alone for meaning. If a node has children, distinguish a collapsed state from a genuine leaf through an explicit visual and accessible indicator.

## Interactive web interface

1. Place the diagram inside its own labeled scroll region. Keep the canvas at a readable intrinsic size; allow horizontal scrolling for deep structures and vertical scrolling for broad structures. Never resize an arbitrarily large canvas to fit the viewport by default. Calculate its dimensions from the actual layout, label extents and padding.
2. Keep the surrounding page fixed in normal layout. Provide standard scrollbars and keyboard-accessible scrolling. Optional zoom controls include zoom in, zoom out, reset to readable scale and fit overview. Fit is a deliberate temporary view, not the default. If pan-by-drag is offered, keep a non-drag alternative. Do not intercept ordinary page scrolling unnecessarily.
3. Provide a synchronized accessible tree or structured list that exposes the same records and permitted actions. Make actionable nodes accessible through native controls or a correctly implemented accessible SVG interaction model. A decorative SVG may be hidden from assistive technology only when its meaningful information and actions are available elsewhere. Do not make every connector focusable.
4. Optional expansion reveals direct children and recomputes the visible layout. Preserve stable ordering, selected record ID, and focus on the originating control. Scroll a deliberately revealed or selected item into view when appropriate; avoid unexpected scrolling on hover. Provide loading, empty and error states for asynchronously retrieved children.
5. Optional architecture details may show the selected record's type, properties and ancestor path in an adjacent panel. Use actual data and authorization. Do not imply node editing or edge creation unless separately approved. For very large trees, use explicit subtree drill-down, search or incremental expansion rather than rendering every node at once.
6. Default to static geometry and immediate updates. An optional 180 ms opacity reveal for newly introduced nodes and their links is sufficient. Do not animate layout via a JavaScript frame loop or replay the entire diagram after a selection. Show final content immediately under reduced motion.

## Static reporting output

This is primarily a web inspection pattern. Do not select a full deep or broad horizontal dendrogram as the default printed report. A report has finite page width and height even in landscape.

For a small hierarchy, a static vector diagram is acceptable only if the entire selected scope and all required labels fit at readable size. Otherwise produce a hierarchy table or indented outline, or split the diagram into named subtree pages with repeated ancestor context. State the scope and omitted branches, and include a structured parent-child table when needed. Never export a cropped scroll viewport, rely on interactive zoom, or shrink the complete diagram into illegibility. Verify the actual output and do not claim PDF accessibility without testing.

## Suggested CSS and SVG implementation

**Timing and defaults:** Static by default; optional 180ms entry with decelerating easing. Suggested level gap 200px, leaf gap 32px, subtree extra gap 12px, node diameter 12px, link stroke 1.5px, label gap 8px, font size .875rem, canvas padding 24px. All values are configurable starting points rather than screenshot measurements.

**Integration:** Use a named .ui-dendrogram-scroll region with a sized .ui-dendrogram SVG. Give the SVG a viewBox matching computed canvas width and height. Set --diagram-width and --diagram-height to those dimensions as CSS lengths. Read layout tokens into the geometry calculation or supply their approved equivalent. The diagram uses physical left-to-right coordinates deliberately; localize label text and define any mirrored layout explicitly. This illustrative SVG fragment connects a root at (24,72) to a child at (224,40).

```html
<svg class="ui-dendrogram" viewBox="0 0 400 144"
     style="--diagram-width: 400px; --diagram-height: 144px"
     aria-hidden="true">
  <path class="ui-dendrogram-link" d="M 24 72 C 124 72 124 40 224 40"/>
  <g class="ui-dendrogram-node">
    <circle cx="24" cy="72" r="6"/>
    <text x="24" y="58" text-anchor="middle">Root</text>
  </g>
  <g class="ui-dendrogram-node">
    <circle cx="224" cy="40" r="6"/>
    <text x="238" y="40" dominant-baseline="middle">Child</text>
  </g>
</svg>
```

The fragment assumes an equivalent accessible hierarchy outside the decorative SVG. Generate real geometry and labels from approved data; do not inject unescaped markup.

```css
.ui-dendrogram-scroll {
  max-inline-size: 100%;
  max-block-size: var(--dendrogram-viewport-max, 70vh);
  min-inline-size: 0;
  overflow: auto;
  border: 1px solid var(--dendrogram-border, #64748b);
}
.ui-dendrogram {
  display: block;
  inline-size: var(--diagram-width);
  block-size: var(--diagram-height);
  max-inline-size: none;
  --dendrogram-level-gap: 200px;
  --dendrogram-leaf-gap: 32px;
  --dendrogram-subtree-gap: 12px;
  --dendrogram-label-gap: 8px;
  --dendrogram-padding: 24px;
}
.ui-dendrogram-link {
  fill: none;
  stroke: var(--dendrogram-link, #94a3b8);
  stroke-width: var(--dendrogram-link-width, 1.5px);
  pointer-events: none;
}
.ui-dendrogram-node circle {
  fill: var(--dendrogram-node, #1e3a5f);
}
.ui-dendrogram-node text {
  fill: var(--dendrogram-text, #111827);
  font-size: var(--dendrogram-font-size, .875rem);
}
.ui-dendrogram-node[data-selected="true"] circle {
  stroke: var(--dendrogram-selection, #2563eb);
  stroke-width: 3px;
}
.ui-dendrogram [data-entering="true"] {
  animation: ui-dendrogram-in var(--ui-motion-indicator, 180ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)) backwards;
}
@keyframes ui-dendrogram-in {
  from { opacity: 0; }
  to { opacity: 1; }
}
.ui-dendrogram [data-entering="true"]:focus-within {
  animation: none;
}
@media (prefers-reduced-motion: reduce), print {
  .ui-dendrogram [data-entering="true"] { animation: none; }
}
@media (forced-colors: active) {
  .ui-dendrogram-link { stroke: CanvasText; }
  .ui-dendrogram-node circle { fill: CanvasText; }
  .ui-dendrogram-node text { fill: CanvasText; }
  .ui-dendrogram-node[data-selected="true"] circle {
    stroke: Highlight;
  }
}
```

Compute node radius and label offsets from the configured sizes. The CSS does not implement layout, scrolling controls, or accessible selection state. An approved tidy-tree or cluster-layout library may supply the geometry if necessary; CSS and SVG provide the rendering. Use existing project dependencies rather than introducing a library automatically.

## Verification

Test root-only, deep, broad, unbalanced and collapsed trees; stable sibling order; accurate parent links; invalid and non-tree data; both alignment modes; label overlap; trailing label visibility; scroll at both axes; narrow screens; zoom and keyboard navigation; accessible equivalent data and actions; async errors; focus recovery; reduced motion; and large-tree performance. If used for architecture inspection, compare displayed nodes and edges to the actual relationship model. If used in a report, verify scope, readability, and complete output at actual page size. Record observed results and limitations.

## References

- [D3 tree layout](https://d3js.org/d3-hierarchy/tree)
- [D3 cluster layout](https://d3js.org/d3-hierarchy/cluster)
- [D3 link shapes](https://d3js.org/d3-shape/link)
- [W3C tree view pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/)
- [W3C complex images](https://www.w3.org/WAI/tutorials/images/complex/)
