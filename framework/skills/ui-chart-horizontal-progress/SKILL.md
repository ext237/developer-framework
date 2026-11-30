---
name: ui-chart-horizontal-progress
description: Reveal horizontal progress or comparison bars from their actual baseline toward their final width. Use only for an approved interface scope.
---

# Chart Horizontal Progress

## Scope

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS for motion and existing project tokens.

## Reference observation

The leaderboard shows multiple colored horizontal bars extending to different lengths. The precise animation timing, normalization and row ordering are not established.

## Procedure

1. Define whether each bar represents bounded progress or a comparison value. Use a common approved scale for comparable leaderboard bars. Calculate actual width from the true data and scale, not from displayed rank or arbitrary visual width.
2. Render the value and label immediately, with an accessible equivalent. Use native progress or meter for the matching semantics; for comparison charts use a readable list or table and decorative bar visuals.
3. Set the final fill width first. Animate an inner visual child using scaleX from the correct logical baseline, not layout width of the row. Keep labels, axes and hit regions fixed. Reverse the origin in right-to-left layouts where the approved scale mirrors.
4. Optionally stagger newly shown bars by their displayed order. Cap delays; do not replay on routine data refresh. Use a signed scale with a zero baseline for negative comparison values, rather than treating them as ordinary progress.
5. Preserve final values and show them immediately in reduced motion. Keep colors supplemental to labels and do not imply activity for an already complete value.

## Suggested CSS implementation

These values are tunable design defaults, not measured video properties.

**Timing and defaults:** 450 ms entry; optional 30 ms stagger per bar, capped at 180 ms; decelerating easing; 6px track height.

**Integration:** Use a decorative .ui-progress-track containing .ui-progress-fill. Set --ui-progress-percent to a validated percentage length (e.g. 72%) and --ui-index to the displayed row index. Provide actual data in text; this example is for nonnegative progress/comparison values.

```css
.ui-progress-track {
  block-size: var(--ui-progress-height, 6px);
  border-radius: var(--ui-progress-radius, 999px);
  background: var(--ui-progress-track, #64748b);
  overflow: hidden;
}
.ui-progress-fill {
  block-size: 100%;
  inline-size: var(--ui-progress-percent, 0%);
  border-radius: inherit;
  background: var(--ui-progress-fill, #2563eb);
  transform-origin: left center;
}
.ui-progress-fill:dir(rtl) { transform-origin: right center; }
.ui-progress-fill[data-entering="true"] {
  animation: ui-progress-in var(--ui-motion-chart, 450ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1))
    min(calc(var(--ui-index, 0) * var(--ui-stagger-bar, 30ms)),
        var(--ui-stagger-bar-cap, 180ms)) backwards;
}
@keyframes ui-progress-in {
  from { transform: scaleX(0); }
  to { transform: scaleX(1); }
}
@media (prefers-reduced-motion: reduce) {
  .ui-progress-fill[data-entering="true"] { animation: none; }
}
```

Set --ui-stagger-bar to 0ms for simultaneous bar entry. Keep a zero value at zero width; never impose a minimum visible fill that misrepresents its magnitude. For signed data or nonmirrored quantitative axes, select origin from the actual scale instead of direction alone.

## Verification

Test zero, full and intermediate values, equal values, shared scaling, invalid data, large collections, updates, labels, zoom, RTL, contrast and reduced motion. Record observed results through the approved project verification process.

## References

- [MDN: CSS animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
