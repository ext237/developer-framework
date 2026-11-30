---
name: ui-hierarchy-radial-tree
description: Display a rooted node-link hierarchy with branches spreading around a central root. Use for approved web interfaces or static reporting output.
---

# Hierarchy Radial Tree

## Scope and design intent

Use for overview of breadth and relationships in a hierarchy where a conventional horizontal tree would be excessively wide. Avoid radial trees when dense long labels or exact side-by-side comparisons dominate.

Use only for the selected component or report. Follow installed accessibility, security, coding and reporting requirements. These patterns are researched design proposals, not observations from the supplied file-browser screenshot. Do not install another skill or introduce a dependency automatically. Prefer CSS and SVG for rendering; use application or report-generation code for validated data and layout calculations.

## Design procedure

1. Validate a rooted tree or explicitly identified forest. Choose stable branch order. Assign each subtree an angular sector proportional to its leaf demand or another declared layout rule; allocate radius from depth. A radial tidy tree is distinct from a radial cluster/dendrogram, which aligns leaves at the outer radius. Choose and label the convention.
2. Compute polar positions: x=cx+r*cos(theta), y=cy+r*sin(theta). Reserve sufficient radial spacing and angular label clearance. Render SVG links between actual parent and child positions. For curved radial links, use intermediate radius (rParent+rChild)/2 at the parent and child angles as cubic control points. Do not use a false edge length to encode a metric unless the scale is defined.
3. Draw the root at center. Make depth rings optional and clearly non-data decoration. Use cards or circles with readable text; avoid rotating labels upside down. At dense levels use branch summaries or an adjacent detail list instead of illegible labels.
4. Keep node hit areas and focus independent of visual dots. If branches collapse, recompute the layout from actual data and maintain deterministic order. Avoid animating an entire rotating diagram by default.

## Interactive web interface

Use a responsive SVG viewBox and an accessible structured outline or equivalent data table. For interactive nodes, provide native controls in an HTML overlay or accessible SVG controls with documented keyboard behavior; ensure selection in the outline updates the diagram. Provide zoom controls and reset, not gesture-only navigation. Offer branch drill-down for dense data. Use CSS only for optional local highlighting or entry; calculations supply geometry.

## Static reporting output

Export the full approved static radial snapshot or separate named branch diagrams. Include root name, depth convention and legend, and a linear parent-child appendix. Avoid relying on tiny perimeter text or hover labels. Use a square or landscape page when suitable and test actual printed size; switch to a conventional tree or subtree pages if labels collide.

For all report formats, use a static layout from the same authorized data model. Remove interactive-only affordances and animations. Apply the project's print/export and accessibility requirements; include a meaningful caption, structured text equivalent for complex diagrams, and explicit scope. Verify the actual generated output, not just the browser preview. Do not claim PDF tagging or accessibility compliance without testing.

## Suggested CSS implementation

**Timing and defaults:** Static by default; optional local 180ms fade; radial spacing 88px, node diameter 12px, label offset 8px, stroke 1.5px. Values are configurable design defaults, not reference measurements.

**Integration:** Generate SVG node groups at calculated x/y and link paths in the same viewBox. Supply circles and text as SVG elements; use computed label anchors and offsets to keep text upright. The following styles do not calculate layout.

```css
.ui-radial-tree {
  display: block;
  inline-size: 100%;
  block-size: auto;
  --radial-level-gap: 88px;
  --radial-label-gap: 8px;
}
.ui-radial-link {
  fill: none;
  stroke: var(--radial-link, #64748b);
  stroke-width: var(--radial-link-width, 1.5px);
}
.ui-radial-node circle {
  r: var(--radial-node-radius, 6px);
  fill: var(--radial-node-fill, #2563eb);
  stroke: var(--radial-node-outline, #fff);
}
.ui-radial-node text {
  fill: var(--radial-text, #111827);
  font-size: var(--radial-label-size, 12px);
}
.ui-radial-node[data-selected="true"] circle {
  stroke: var(--radial-selection, #111827);
  stroke-width: 3px;
}
@media (forced-colors: active) {
  .ui-radial-link { stroke: CanvasText; }
  .ui-radial-node circle { fill: Highlight; stroke: CanvasText; }
  .ui-radial-node text { fill: CanvasText; }
}
```

## Verification

Test root-only, uneven branches, dense leaves, angle wraparound, correct link endpoints, long labels, keyboard outline, resize, export legibility and complete hierarchy equivalence. Record actual checks and unresolved limitations. Verify that static output contains the intended final data and no hidden entry-animation state.

## References

- [D3 tree layout](https://d3js.org/d3-hierarchy/tree)
- [D3 cluster layout](https://d3js.org/d3-hierarchy/cluster)
- [W3C: Complex images](https://www.w3.org/WAI/tutorials/images/complex/)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
