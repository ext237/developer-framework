---
name: ui-hierarchy-node-link-tree
description: Display a rooted hierarchy as named node cards joined by straight, orthogonal, or curved links. Use for approved web interfaces or static reporting output.
---

# Hierarchy Node Link Tree

## Scope and design intent

Use when the primary question is which records belong to which parents, including project breakdowns and dependency-free ownership trees. A horizontal tree or vertical tree is a layout choice, not a different data model.

Use only for the selected component or report. Follow installed accessibility, security, coding and reporting requirements. These patterns are researched design proposals, not observations from the supplied file-browser screenshot. Do not install another skill or introduce a dependency automatically. Prefer CSS and SVG for rendering; use application or report-generation code for validated data and layout calculations.

## Design procedure

1. Accept stable node IDs, parent IDs, sibling order, labels and approved metadata. Validate one parent per nonroot node, no cycles, and no orphan links; handle a forest explicitly. Do not silently force a graph with multiple parents into a tree.
2. Lay out nodes by depth and sibling order. For fixed card dimensions a tidy-tree layout can compute the breadth coordinate; for variable heights measure or reserve dimensions and allocate nonoverlapping subtree bounds. Place cards with sufficient label and focus space. Derive link endpoints from the centers of the facing card edges.
3. Draw links in a separate SVG layer behind the cards in the same coordinate system. Select straight segments, orthogonal elbows, or cubic Bézier curves. For a left-to-right tree, let source (sx,sy) and target (tx,ty) be the right and left edge centers respectively; let m=(sx+tx)/2. The curved path is M sx sy C m sy, m ty, tx ty. For top-down, use midpoint y and swap axes. Regenerate geometry after layout changes, not on every animation frame. Keep links out of hit testing.
4. Distinguish nodes, links, selection, and focus. Connection points may be small decorative dots on card edges; do not imply editable ports unless that behavior is actually supported. Keep text readable and links clear. Use labels or a legend if edge style conveys meaning.

## Interactive web interface

Use HTML buttons or links inside positioned node cards for actionable records; use ordinary headings and text for static nodes. Offer a parallel semantic tree/list or an equivalent structured hierarchy with the same accessible actions if the spatial view is complex. Provide keyboard-accessible zoom/reset and a non-drag way to pan or navigate; never require drag alone. Expansion recalculates visible descendants and link geometry; keep focus on the originating node and preserve the selected ID. Use a 180ms local entry fade only when selected; do not delay state or interpolate links through unrelated nodes. A measured layout or approved hierarchy library may compute positions; CSS/SVG handle rendering.

## Static reporting output

Render the approved hierarchy snapshot to vector SVG or a native vector diagram with fixed bounds, readable text, caption, root label and a structured parent-child appendix. Include the scope, date and any omitted branches. Prefer landscape for a wide tree; split large trees by named subtrees onto separate pages and repeat their ancestor path. Do not shrink labels below the report's readability threshold. Do not export a viewport screenshot or require tooltips, zoom, or expansion. Preserve selectable text where the output supports it and verify PDF text alternatives or accompanying structure.

For all report formats, use a static layout from the same authorized data model. Remove interactive-only affordances and animations. Apply the project's print/export and accessibility requirements; include a meaningful caption, structured text equivalent for complex diagrams, and explicit scope. Verify the actual generated output, not just the browser preview. Do not claim PDF tagging or accessibility compliance without testing.

## Suggested CSS implementation

**Timing and defaults:** Static by default; optional 180ms entry with ease-out; card width 160px, minimum height 48px, depth gap 56px, sibling gap 20px, link stroke 1.5px, radius 8px. Values are configurable design defaults, not reference measurements.

**Integration:** Use a positioned .ui-node-tree canvas with explicit computed width/height; a sibling SVG link layer uses a matching viewBox and each path's generated d. Node wrappers receive --node-x and --node-y as measured lengths in the canvas coordinate space. Use left/top for physical coordinates. Example path for endpoints (160,24) and (216,84): M 160 24 C 188 24 188 84 216 84.

```css
.ui-node-tree {
  position: relative;
  inline-size: var(--tree-width);
  block-size: var(--tree-height);
  --tree-card-width: 160px;
  --tree-depth-gap: 56px;
  --tree-sibling-gap: 20px;
}
.ui-tree-links {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}
.ui-tree-link {
  fill: none;
  stroke: var(--tree-link-color, #64748b);
  stroke-width: var(--tree-link-width, 1.5px);
}
.ui-tree-node {
  position: absolute;
  left: var(--node-x);
  top: var(--node-y);
  box-sizing: border-box;
  inline-size: var(--tree-card-width, 160px);
  min-block-size: var(--tree-card-height, 48px);
  padding: 8px;
  border: 1px solid var(--tree-border, #64748b);
  border-radius: var(--tree-radius, 8px);
  background: var(--tree-surface, #fff);
  color: var(--tree-text, #111827);
}
.ui-tree-node[data-entering="true"] {
  animation: ui-tree-node-in var(--ui-motion-indicator, 180ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)) backwards;
}
@keyframes ui-tree-node-in { from { opacity: 0; } to { opacity: 1; } }
.ui-tree-node:focus-within { animation: none; }
@media (prefers-reduced-motion: reduce), print {
  .ui-tree-node[data-entering="true"] { animation: none; }
}
```

## Verification

Check tree validation, forests, variable label lengths, overlap, endpoint alignment, orientation, expansion, keyboard alternative, zoom, reduced motion, and report pagination and label legibility. Record actual checks and unresolved limitations. Verify that static output contains the intended final data and no hidden entry-animation state.

## References

- [D3 tree layout](https://d3js.org/d3-hierarchy/tree)
- [D3 link shapes](https://d3js.org/d3-shape/link)
- [W3C: Complex images](https://www.w3.org/WAI/tutorials/images/complex/)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)

## Optional compact horizontal variation

For a lightweight dot-and-label diagram with curved links and a scrollable intrinsic-size canvas, select `ui-hierarchy-horizontal-dendrogram` instead of the card-based presentation. The compact variation is intended primarily for interactive architecture and hierarchy inspection and documents explicit limits on static reports. Neither skill automatically activates the other.
