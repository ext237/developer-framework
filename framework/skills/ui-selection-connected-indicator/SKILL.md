---
name: ui-selection-connected-indicator
description: Design an optional moving selection background that visually connects a selected item to a neighboring rail or panel. Use only for an approved interface scope.
---

# Selection Connected Indicator

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The white selected row visually joins the white action rail; the highlight moves between Home, Measure, and Reduce while the rail remains in place.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Derive selection from the actual current destination or selected item. Use appropriate native semantics and current or selected state for the control type.
2. Render a decorative background aligned with the selected item's bounds. If the layout includes a rail, join the background to that rail without covering labels or controls.
3. Use an existing layout mechanism or a measured transform for optional movement between items. Update the semantic state immediately; do not wait for the animation.
4. Recalculate alignment after resize, font loading, zoom, scrolling, or item changes if geometry is measured. Retarget interrupted transitions to the latest selection.
5. Keep hover and focus separate from persistent selection. Make the static selected state clear when the rail is absent or reduced motion is enabled.
6. Use project tokens for shape and contrast; do not require the video's white color.

## Verification

Test selection across nonadjacent items, rapid changes, keyboard activation, resize, zoom, contrast, and reduced motion. Verify the highlight follows actual selection.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 240 ms, standard curve; radius 10px.

**Integration:** Use a positioned rail with one decorative indicator, aria-hidden=true. Provide --ui-selected-y and --ui-selected-size as measured lengths or deterministic grid geometry, and an actual adjacent rail if selected. Keep semantic selection on the control.

```css
.ui-selection-track { position: relative; isolation: isolate; }
.ui-selection-indicator {
  position: absolute;
  inset-block-start: 0;
  inset-inline: 0;
  block-size: var(--ui-selected-size, 2.75rem);
  transform: translateY(var(--ui-selected-y, 0px));
  background: var(--ui-selected-bg, #e5e7eb);
  border-start-start-radius: var(--ui-selection-radius, 10px);
  border-end-start-radius: var(--ui-selection-radius, 10px);
  pointer-events: none;
  z-index: -1;
  transition: transform var(--ui-motion-layout, 240ms)
      var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1)),
    block-size var(--ui-motion-layout, 240ms)
      var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1));
}
@media (prefers-reduced-motion: reduce) {
  .ui-selection-indicator { transition: none; }
}
```

Match the adjacent rail background, and join the edges with no gap. For variable row geometry, use a ResizeObserver and existing state to update the CSS variables; CSS performs the movement. Use logical axis alternatives for nonvertical layouts.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
