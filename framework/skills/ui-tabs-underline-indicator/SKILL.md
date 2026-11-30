---
name: ui-tabs-underline-indicator
description: Display the current in-page tab with an optional moving underline indicator. Use only for an approved interface scope.
---

# Tabs Underline Indicator

## Scope and design intent

Communicate the active content section without treating transient hover as selection.

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS and SVG for visual effects and reuse existing project tokens.

## Reference observation

The last dashboard recording shows horizontal labels and an underline indicating the active tab. Movement, exact geometry and easing are not established.

## Procedure

1. Distinguish in-page tabs from route navigation. Use the APG tabs model for panels within a page (tablist, tab, tabpanel, aria-selected and relationships); for route links use native links with aria-current instead. Never mix the two interaction models.
2. Keep selection derived from the actual displayed panel or route. Support the appropriate keyboard interaction, including arrow movement, Home/End where provided, and activation with Enter/Space for manual tabs. Use automatic activation only when panel display is immediate.
3. Prefer a static underline on the actual selected tab as the robust baseline. For a moving indicator, render a single decorative element within a positioned tab strip. Measure the selected label or tab bounds relative to the strip, including scroll offsets; assign the inline position and width. Update on resize, font changes, zoom or scrolling.
4. Animate the single underline between actual selected positions, not on focus or hover alone. Keep focus indication visible and independent. Handle interruption by retargeting the CSS transition. Do not delay rendering the actual panel.
5. In narrow or wrapped layouts, use a scrollable single-row strip or an immediate per-tab underline rather than sliding across unrelated rows. Respect RTL and reduced motion.

## Suggested CSS implementation

These values are configurable design defaults, not exact measurements from the reference.

**Timing and defaults:** 180 ms position and width transition, standard easing; 2px underline thickness.

**Integration:** Use .ui-tab-strip containing a decorative aria-hidden .ui-tab-indicator and actual tab controls. Set --ui-tab-x to physical left offset and --ui-tab-width to measured width; the CSS uses physical X deliberately for a measured geometry. For fixed equal-width tabs, derive geometry from the index. Use the static fallback until valid measured geometry is ready.

```css
.ui-tab-strip { position: relative; }
.ui-tab-indicator {
  position: absolute;
  left: 0;
  inset-block-end: 0;
  inline-size: var(--ui-tab-width, 0px);
  block-size: var(--ui-tab-line, 2px);
  translate: var(--ui-tab-x, 0px) 0;
  background: var(--ui-tab-color, currentColor);
  pointer-events: none;
  transition: translate var(--ui-motion-indicator, 180ms)
      var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1)),
    inline-size var(--ui-motion-indicator, 180ms)
      var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1));
}
.ui-tab-strip:not([data-indicator-ready="true"])
  :is([aria-selected="true"], [aria-current="page"]) {
  box-shadow: inset 0 calc(-1 * var(--ui-tab-line, 2px)) currentColor;
}
@media (prefers-reduced-motion: reduce) {
  .ui-tab-indicator { transition: none; }
}
@media (forced-colors: active) {
  .ui-tab-indicator { background: Highlight; forced-color-adjust: none; }
}
```

Keep the underline independent of hover underline variants. The actual tab primitive controls focus and panel visibility; CSS does not implement the tab widget.

## Verification

Test selected state, focus versus selection, manual/automatic activation, variable tab widths, scrolling, resizing, font changes, RTL, reduced motion and forced colors. Record observed results through the approved project verification process.

## References

- [W3C: Tabs Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
