---
name: ui-chart-bar-growth
description: Reveal chart bars from their actual baseline toward their final data geometry. Use only for an approved interface scope.
---

# Chart Bar Growth

## Scope

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not activate related skills or introduce dependencies automatically.

## Reference observation

The dashboard in the third recording contains columns that grow toward their final height, with a possible stagger. Exact timing and source implementation are not established.

## Procedure

Compute the final bar geometry from real data and the actual chart scale before animation. Keep axes, labels, accessible data, and layout stable. For ordinary vertical CSS bars, animate scaleY from zero at the baseline; for SVG or other orientations, select the correct origin and axis. For negative values use the zero baseline, not the plot bottom. Do not animate missing values or fabricate values. Cap stagger and skip repeated animation on routine rerenders. Render final geometry under reduced motion.

## Verification

Test positive, zero, negative and missing values, different scales, responsive layout, keyboard tooltips, and reduced motion. Record observed results through the approved verification process.

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 450 ms, decelerate curve; 30 ms stagger, maximum 180 ms.

**Integration:** Render each bar at its computed final height and baseline position; set --ui-index for entry order. The example is for vertical positive bars; use origin at the zero baseline (top for negative bars) as appropriate.

```css
.ui-bar-enter {
  transform-origin: var(--ui-bar-origin, center bottom);
  animation: ui-bar-grow var(--ui-motion-chart, 450ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1))
    min(calc(var(--ui-index, 0) * var(--ui-stagger-bar, 30ms)),
        var(--ui-stagger-bar-cap, 180ms)) backwards;
}
@keyframes ui-bar-grow {
  from { transform: scaleY(0); }
  to { transform: scaleY(1); }
}
@media (prefers-reduced-motion: reduce) {
  .ui-bar-enter { animation: none; }
}
```

Use a separate visual child if the chart library already applies transforms. For SVG use transform-box: fill-box and an appropriate origin after checking the target browsers. Keep hit regions and accessible values fixed.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
