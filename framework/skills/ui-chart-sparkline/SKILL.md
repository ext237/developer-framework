---
name: ui-chart-sparkline
description: Display a small inline trend chart inside a metric card, optionally with a progressive line reveal. Use only for an approved interface scope.
---

# Chart Sparkline

## Scope and design intent

Provide compact trend context beside a metric while keeping the main value and comparison period readable.

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS and SVG for visual effects and reuse existing project tokens.

## Reference observation

The last video shows small trend lines inside metric cards. The recording does not establish their scale, labels or exact animation durations.

## Procedure

1. Define the metric, time window, units, missing values, and actual scale. Use comparable scales for comparable cards when the design implies comparison. Do not exaggerate small differences without clearly communicating the scale.
2. Render the current value and a concise accessible trend description or accessible data alternative. A decorative sparkline can be aria-hidden when the equivalent information is provided separately. Do not use the chart as the only way to convey a significant trend.
3. Use compact SVG geometry with a stable aspect ratio and padding sufficient for line caps. Keep the main number and labels outside the SVG. Use actual points and preserve missing-value gaps.
4. Prefer a static line for dense cards. If initial motion is selected, normalize the line path with pathLength=100 and apply a short stroke reveal. Do not automatically enable the separate full chart or number-counting skill. Avoid stacking several competing effects on one card.
5. Show the final trend immediately on ordinary refresh and reduced motion. Provide an honest empty state for insufficient data.

## Suggested CSS implementation

These values are configurable design defaults, not exact measurements from the reference.

**Timing and defaults:** Static by default; optional 450 ms decelerating stroke reveal; suggested 96x28px visual box and 2px stroke.

**Integration:** Use SVG viewBox='0 0 96 28' with a path computed from data, pathLength='100', and .ui-sparkline-path. Use .ui-sparkline on SVG, and set data-entering on the path only when the project selects the optional reveal. Provide the metric and trend description as real text.

```css
.ui-sparkline {
  display: block;
  inline-size: min(100%, var(--ui-sparkline-width, 96px));
  block-size: auto;
  aspect-ratio: 96 / 28;
}
.ui-sparkline-path {
  fill: none;
  stroke: var(--ui-sparkline-color, #2563eb);
  stroke-width: var(--ui-sparkline-stroke, 2px);
  stroke-linecap: round;
  stroke-linejoin: round;
  stroke-dasharray: 100 100;
  stroke-dashoffset: 0;
}
.ui-sparkline-path[data-entering="true"] {
  animation: ui-sparkline-draw var(--ui-motion-sparkline, 450ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)) backwards;
}
@keyframes ui-sparkline-draw {
  from { stroke-dashoffset: 100; }
  to { stroke-dashoffset: 0; }
}
@media (prefers-reduced-motion: reduce) {
  .ui-sparkline-path[data-entering="true"] { animation: none; }
}
```

Use text, symbols or labels rather than red/green alone to distinguish trends. The small box is a suggestion; preserve legibility and accessible data rather than enforcing it.

## Verification

Check missing and single values, flat lines, rising and falling trends, comparable scales, narrow cards, zoom, contrast, data refresh and reduced motion. Record observed results through the approved project verification process.

## References

- [MDN: SVG pathLength](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pathLength)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
