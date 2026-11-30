---
name: ui-data-count-up
description: Animate a visual numeric display toward its final value without changing authoritative data. Use only for an approved interface scope.
---

# Data Count Up

## Scope

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not activate related skills or introduce dependencies automatically.

## Reference observation

Dashboard metrics in the third recording change through intermediate numeric values before settling. Exact timing and source implementation are not established.

## Procedure

Render the final value as authoritative text immediately. Use a separate decorative display only when the project can keep the final accessible value available. Prefer a typed CSS integer counter for simple nonnegative integers. Use application formatting and a bounded requestAnimationFrame loop or an approved existing library for currency, decimals, localized formatting, or signed values when needed. Keep the final value accurate and cancel obsolete animation on updates or removal. Never announce each intermediate value. With reduced motion, show only the final value.

## Verification

Test zero, large values, updates during animation, locale and formatting, reduced motion, screen-reader output, and exact final values. Record observed results through the approved verification process.

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 500 ms, decelerate curve; no stagger by default.

**Integration:** For a nonnegative integer example, render the final accessible value as real text. Use a separate aria-hidden visual span with --ui-target set to the trusted integer. Keep final visible text as the fallback; the opt-in class may be added only when the runtime supports registered custom properties and generated counter content. Use the existing accessible visually-hidden utility for the real value in that mode.

```css
@property --ui-display-integer {
  syntax: "<integer>";
  inherits: false;
  initial-value: 0;
}
.ui-count-visual {
  --ui-display-integer: var(--ui-target, 0);
  counter-reset: ui-count var(--ui-display-integer);
  font-variant-numeric: tabular-nums;
}
.ui-count-visual::after { content: counter(ui-count); }
.ui-count-visual[data-entering="true"] {
  animation: ui-count-in var(--ui-motion-data, 500ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1));
}
@keyframes ui-count-in {
  from { --ui-display-integer: 0; }
  to { --ui-display-integer: var(--ui-target, 0); }
}
@media (prefers-reduced-motion: reduce) {
  .ui-count-visual[data-entering="true"] { animation: none; }
}
```

CSS counters do not reliably format currency, percentages, locale grouping, or fractional values. Use a bounded requestAnimationFrame loop and Intl.NumberFormat when accurate visual formatting is needed; skip animation if reduced motion is requested, cancel on update, and always render the exact final text. Never replace authoritative data with intermediate values.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
