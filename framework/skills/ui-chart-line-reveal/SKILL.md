---
name: ui-chart-line-reveal
description: Reveal a line or area chart from authoritative geometry with a CSS-driven stroke animation. Use only for an approved interface scope.
---

# Chart Line Reveal

## Scope and design intent

Communicate the shape of a trend without distorting its underlying values or pretending the data is still being collected.

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS and SVG for visual effects and reuse existing project tokens.

## Reference observation

The final recording shows a larger shaded area chart whose line becomes visible progressively from left to right, as well as smaller trends. Exact timings and how the area is rendered are not established.

## Procedure

1. Compute final chart points, scale, axes and gaps from actual data. Keep axes, legend, labels, data table or equivalent accessible values available immediately. Preserve missing data gaps instead of drawing an unsupported connection.
2. Render the final area and line as SVG paths or use the approved existing chart primitive. For the video-inspired variant, show the static area first and draw the line over it. Alternatively reveal both together only when approved.
3. Set pathLength="100" on each visible line path. Use stroke-dasharray and stroke-dashoffset to draw along its geometry; the path order determines direction. For multiple disconnected paths, animate each separately or assign durations based on the approved sequence. Do not animate unrelated series by default.
4. Keep axes, hit geometry and accessible values fixed. Preserve contrast; a dashed line style requires a separate mask-based reveal or an immediate fallback rather than overwriting its semantic dash pattern.
5. Apply the entry state once per chosen chart entry, not every data refresh. On changes, use the final geometry immediately unless a separate update animation is selected. Under reduced motion show the final chart instantly.

## Suggested CSS implementation

These values are configurable design defaults, not exact measurements from the reference.

**Timing and defaults:** 600 ms line drawing, decelerating curve; area static or optional separately selected short opacity reveal; 2px stroke.

**Integration:** Render SVG with actual d geometry; use pathLength=100 on each solid line path, .ui-chart-line on the line, and .ui-chart-area on the corresponding static area. Set data-entering for the approved initial reveal only. Provide accessible values outside decorative SVG or use the chart's appropriate accessibility model.

```css
.ui-chart-area {
  fill: var(--ui-chart-area, rgb(37 99 235 / 15%));
}
.ui-chart-line {
  fill: none;
  stroke: var(--ui-chart-line, #2563eb);
  stroke-width: var(--ui-chart-line-width, 2px);
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-dasharray: 100 100;
  stroke-dashoffset: 0;
}
.ui-chart-line[data-entering="true"] {
  animation: ui-line-draw var(--ui-motion-line, 600ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)) backwards;
}
@keyframes ui-line-draw {
  from { stroke-dashoffset: 100; }
  to { stroke-dashoffset: 0; }
}
@media (prefers-reduced-motion: reduce) {
  .ui-chart-line[data-entering="true"] { animation: none; }
}
```

Use numeric dash lengths normalized by pathLength, not percentages of the viewport. Path tracing follows path distance, not uniform time-axis progression; use a horizontal clip reveal if the approved effect must advance at a constant x-coordinate rate.

## Verification

Check empty, single-point, flat, discontinuous and multiple series, negative values, correct final geometry, scale changes, responsive layout, pointer/keyboard access to data and reduced motion. Record observed results through the approved project verification process.

## References

- [MDN: SVG pathLength](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pathLength)
- [MDN: SVG stroke-dasharray](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-dasharray)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
