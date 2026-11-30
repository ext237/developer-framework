---
name: ui-hierarchy-treemap
description: Display hierarchical part-to-whole quantities as nested rectangles whose areas represent a declared metric. Use for approved web interfaces or static reporting output.
---

# Hierarchy Treemap

## Scope and design intent

Use to compare relative magnitude within a hierarchy, such as storage by folder or spending by department. Do not use when the main question is parent-child navigation or when the data has no meaningful additive nonnegative weight.

Use only for the selected component or report. Follow installed accessibility, security, coding and reporting requirements. These patterns are researched design proposals, not observations from the supplied file-browser screenshot. Do not install another skill or introduce a dependency automatically. Prefer CSS and SVG for rendering; use application or report-generation code for validated data and layout calculations.

## Design procedure

1. Define the metric, unit, time window, hierarchy and aggregation method. Validate nonnegative finite leaf weights. Count each value once; if a parent has its own direct value, represent it as a separate child or use an explicitly defined aggregation. Do not double-count parent totals. Distinguish zero, missing and excluded values; never fabricate a minimum visible area.
2. Compute a nested rectangular layout with a deterministic ordering and selected tiling strategy, such as squarified or slice-and-dice. Use an approved layout algorithm or existing chart library; CSS grid alone does not guarantee proportional areas. Keep each child's rectangle inside the parent's bounds. Reserve padding and labels deliberately; document that decorative gaps reduce visible area.
3. Give each cell its actual bounds, color and text. Color can encode a declared secondary dimension or group, with a legend; do not use color alone. Show names and exact values where space permits. Use the adjacent list/table for small cells rather than fitting unreadably tiny labels.
4. Keep totals and displayed proportions correct. For zero-total groups use an explicit no-data state. Avoid mixing incomparable units, negative magnitudes or arbitrary sizing. Verify rounding and scope, and use stable layout on updates when possible.

## Interactive web interface

Use SVG rectangles or absolutely positioned HTML cells from computed geometry. If cells are actionable, provide named native controls or a synchronized accessible data table with equivalent drill-down. Include a breadcrumb and reset when drilling into a group, and clearly update the displayed total and scope. Keep interaction available without hover; use tooltips only as supplementary detail. Prefer immediate geometry changes; optional 180ms local opacity transition is sufficient. Do not animate misleading intermediate rectangle sizes.

## Static reporting output

Export a static vector treemap with title, metric, unit, time period, total, legend, group boundaries and exact-value table. Include an explicit note for excluded or zero values. For dense reports, split into group-specific treemaps with comparable scale only if the comparison is intended; state if each panel uses its own total. Verify printed labels and grayscale. Never rely on a tooltip or color alone.

For all report formats, use a static layout from the same authorized data model. Remove interactive-only affordances and animations. Apply the project's print/export and accessibility requirements; include a meaningful caption, structured text equivalent for complex diagrams, and explicit scope. Verify the actual generated output, not just the browser preview. Do not claim PDF tagging or accessibility compliance without testing.

## Suggested CSS implementation

**Timing and defaults:** Static by default; optional 180ms local fade. Suggested parent padding 4px, cell gap 2px, label padding 4px, border 1px. Geometry and weights are data, not styling tokens. Values are configurable design defaults, not reference measurements.

**Integration:** Generate x, y, width and height from the approved treemap layout. Render SVG rect and text at computed positions, or HTML .ui-treemap-cell positioned with pixel or percentage CSS variables within a sized container. The example uses physical coordinate lengths and assumes the layout engine already reserves gaps.

```css
.ui-treemap {
  position: relative;
  inline-size: 100%;
  block-size: var(--treemap-height, 24rem);
  --treemap-gap: 2px;
  --treemap-parent-padding: 4px;
}
.ui-treemap-cell {
  position: absolute;
  left: var(--cell-x);
  top: var(--cell-y);
  width: var(--cell-width);
  height: var(--cell-height);
  box-sizing: border-box;
  border: 1px solid var(--treemap-border, #fff);
  padding: var(--treemap-label-padding, 4px);
  background: var(--cell-color, #dbeafe);
  color: var(--cell-text, #172554);
  overflow: hidden;
}
.ui-treemap-cell[data-label-fits="false"] .ui-treemap-label {
  display: none;
}
.ui-treemap-cell:focus-visible {
  outline: 2px solid var(--treemap-focus, #111827);
  outline-offset: -2px;
}
@media (forced-colors: active) {
  .ui-treemap-cell { border-color: CanvasText; }
}
```

## Verification

Check weight sums, zero/missing/negative values, no overlap, containment, area ratios before padding, labels, legend, keyboard drill-down, resize, report scope and exact-value table. Record actual checks and unresolved limitations. Verify that static output contains the intended final data and no hidden entry-animation state.

## References

- [D3 treemap layout](https://d3js.org/d3-hierarchy/treemap)
- [D3 hierarchy aggregation](https://d3js.org/d3-hierarchy/hierarchy)
- [W3C: Complex images](https://www.w3.org/WAI/tutorials/images/complex/)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
