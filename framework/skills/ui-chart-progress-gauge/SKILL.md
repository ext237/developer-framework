---
name: ui-chart-progress-gauge
description: Animate a single progress or quota value along a circular or semicircular track. Use only for an approved interface scope.
---

# Chart Progress Gauge

## Scope

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS for motion and existing project tokens.

## Reference observation

The dashboard quota gauge increases from approximately 48% through 70% to 72%; a later view shows smaller circular metric gauges. Exact arc geometry, timing and data update mechanism are not known.

## Procedure

1. Define the actual metric, unit, minimum, maximum and value. Normalize the valid value to a 0–100 visual percentage. Preserve the real value and use an honest empty or out-of-range state; do not silently misrepresent data.
2. Render an accessible textual value and label immediately. Use native meter for a bounded measurement or progress for task completion when appropriate; otherwise provide an equivalent accessible value and decorative chart. Keep intermediate animation values out of accessibility announcements.
3. Use an SVG track and fill with matching path geometry. Normalize pathLength to 100. Set the dash array from the final normalized value and animate from an empty fill using CSS. Use a circle for a complete gauge or a path for an arc; align the start angle to the intended design.
4. Keep the track, text and chart size fixed. Optionally show a marker at the fill endpoint only when it follows actual geometry. For a changing real value, transition from the current visual amount if supported instead of replaying from zero; use an immediate update if interrupted animation is unreliable.
5. Under reduced motion, show the actual final fill and text immediately. Do not automatically enable numeric count-up or animate every small refresh.

## Suggested CSS implementation

These values are tunable design defaults, not measured video properties.

**Timing and defaults:** 500 ms initial reveal, decelerating easing; 8px stroke; rounded caps optional.

**Integration:** Example: SVG viewBox='0 0 120 70' containing two identical paths d='M 10 60 A 50 50 0 0 1 110 60' with pathLength='100', classes ui-gauge-track and ui-gauge-fill, and a separate real text label. Set --ui-gauge-value to the validated normalized number (e.g. 72). Mark decorative SVG aria-hidden=true; provide accessible label/value outside it.

```css
.ui-gauge-track, .ui-gauge-fill {
  fill: none;
  stroke-width: var(--ui-gauge-stroke, 8px);
  stroke-linecap: round;
}
.ui-gauge-track {
  stroke: var(--ui-gauge-track-color, #64748b);
}
.ui-gauge-fill {
  stroke: var(--ui-gauge-fill-color, #2563eb);
  stroke-dasharray: var(--ui-gauge-value, 0) 100;
}
.ui-gauge-fill[data-entering="true"] {
  animation: ui-gauge-in var(--ui-motion-gauge, 500ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)) backwards;
}
@keyframes ui-gauge-in {
  from { stroke-dasharray: 0 100; }
  to { stroke-dasharray: var(--ui-gauge-value, 0) 100; }
}
.ui-gauge-fill[data-zero="true"] { visibility: hidden; }
@media (prefers-reduced-motion: reduce) {
  .ui-gauge-fill[data-entering="true"] { animation: none; }
}
```

Set data-zero for actual zero when rounded caps would leave a visible dot. The SVG path and stroke width must fit the viewBox. A gauge is not a donut composition chart; select the donut skill for multiple proportional categories.

## Verification

Test zero, 100%, intermediate values, invalid inputs, units and labels, changing values, narrow layouts, contrast, screen-reader values and reduced motion. Record observed results through the approved project verification process.

## References

- [MDN: CSS animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
