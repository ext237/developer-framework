---
name: ui-chart-donut-reveal
description: Reveal a donut chart progressively around its circle without altering its segment data. Use only for an approved interface scope.
---

# Chart Donut Reveal

## Scope

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not activate related skills or introduce dependencies automatically.

## Reference observation

A dashboard ring chart in the third recording progressively shows its colored segments around the circle. Exact timing and source implementation are not established.

## Procedure

Calculate final segment boundaries from authoritative data. Render the legend and numeric equivalents immediately. Prefer SVG geometry or a static conic gradient with an independently animated reveal mask. Keep the hole, segment order, starting angle, and final proportions fixed. Do not animate the underlying data proportions for an entry-only reveal. Handle empty and zero-total data with an approved empty state. With reduced motion, show all final segments immediately.

## Verification

Test zero totals, single and multiple segments, segment boundaries, legend accuracy, contrast, data updates, and reduced motion. Record observed results through the approved verification process.

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 550 ms, decelerate curve; default start at 12 o'clock.

**Integration:** Render static final segment colors and boundaries as --ui-donut-segments (a trusted list of conic-gradient stops). Render a real legend and equivalent values. The outer wrapper sweeps a reveal mask while the inner element defines the fixed ring; apply entry only when supported.

```css
@property --ui-donut-sweep {
  syntax: "<angle>";
  inherits: false;
  initial-value: 360deg;
}
.ui-donut-ring {
  aspect-ratio: 1;
  border-radius: 50%;
  background: conic-gradient(from var(--ui-donut-start, 0deg),
    var(--ui-donut-segments, #2563eb 0deg 360deg));
  mask-image: radial-gradient(circle, transparent 0
    var(--ui-donut-hole, 58%), #000 var(--ui-donut-hole, 58%));
}
@supports (mask-image: conic-gradient(#000, transparent)) {
  .ui-donut-reveal {
    --ui-donut-sweep: 360deg;
    mask-image: conic-gradient(from var(--ui-donut-start, 0deg),
      #000 0deg var(--ui-donut-sweep),
      transparent var(--ui-donut-sweep) 360deg);
  }
  .ui-donut-reveal[data-entering="true"] {
    animation: ui-donut-in var(--ui-motion-donut, 550ms)
      var(--ui-ease-out, cubic-bezier(0, 0, .2, 1));
  }
}
@keyframes ui-donut-in {
  from { --ui-donut-sweep: 0deg; }
  to { --ui-donut-sweep: 360deg; }
}
@media (prefers-reduced-motion: reduce) {
  .ui-donut-reveal[data-entering="true"] { animation: none; }
}
```

The radial percentage is relative to the gradient's sizing circle; set the desired ring thickness in the actual chart. If CSS mask or typed-property support is insufficient, render an unanimated SVG donut. SVG is also preferable when individual segments need semantic or pointer interactions.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
