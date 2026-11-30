---
name: ui-hover-sliding-indicator
description: Create a single sliding decorative highlight that follows pointer hover across interactive rows. Use only for an approved interface scope.
---

# Hover Sliding Indicator

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

In the second sidebar recording, one full-width translucent highlight with thin horizontal edges moves vertically between rows, including across a group divider. The pointer moves before the highlight reaches its destination. Selection behavior on pointer exit is not established.

## Procedure

1. Use a positioned container around the eligible rows. Render one decorative indicator behind the row content. Set pointer-events to none and exclude it from accessibility semantics.
2. On pointer entry into an eligible row, measure its bounds relative to the indicator container, including scroll offsets where applicable. Set the indicator width, height, and position from those bounds. Reuse the same indicator across groups if the approved design spans groups.
3. Move the existing indicator to the next row with a transform transition. If row heights differ, adjust the indicator height. Start the first appearance at the target rather than sliding from an unrelated location. Retarget from the current visual position during rapid pointer movement.
4. Use configurable color, opacity, top and bottom border, duration, and easing tokens. A suggested starting duration is 180 ms with ease-out. These values are design defaults, not measurements from the video.
5. On pointer exit from the eligible region, fade or hide the hover indicator according to the approved design. Keep selection and visible keyboard focus independent. Do not change navigation state on hover. Disable pointer-only hover behavior on input that cannot hover.
6. Recompute bounds on layout changes, scrolling, resize, font changes, or sidebar expansion. With reduced motion, move the indicator immediately without a sliding or fading transition. Do not stack a separate row hover background unless the combination is explicitly approved.

## Verification

Move across adjacent and nonadjacent rows, group gaps, and rows of different heights. Test pointer exit, reentry, rapid reversals, scrolling, resize, zoom, keyboard focus, touch, selection independence, and reduced motion. Verify that the same indicator moves and that row content, focus, and hit areas remain stationary.
Record observed results through the approved project verification process.

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 180 ms, decelerate curve; 1px edge borders.

**Integration:** Render one aria-hidden indicator in a positioned scrolling region. Set --ui-hover-y and --ui-hover-size from the currently hovered row relative to that region, and set data-hovering only while an eligible row is hovered. Provide initial geometry before revealing.

```css
.ui-hover-track { position: relative; isolation: isolate; }
.ui-hover-indicator {
  position: absolute;
  inset-block-start: 0;
  inset-inline: 0;
  box-sizing: border-box;
  block-size: var(--ui-hover-size, 2.75rem);
  transform: translateY(var(--ui-hover-y, 0px));
  background: var(--ui-hover-bg, rgb(128 128 128 / 18%));
  border-block: var(--ui-hover-edge-width, 1px) solid
    var(--ui-hover-edge, rgb(128 128 128 / 35%));
  opacity: 0;
  pointer-events: none;
  z-index: -1;
}
@media (hover: hover) {
  .ui-hover-track[data-hovering="true"] .ui-hover-indicator {
    opacity: 1;
    transition: transform var(--ui-motion-indicator, 180ms)
        var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)),
      block-size var(--ui-motion-indicator, 180ms)
        var(--ui-ease-out, cubic-bezier(0, 0, .2, 1));
  }
}
@media (prefers-reduced-motion: reduce) {
  .ui-hover-track[data-hovering="true"] .ui-hover-indicator { transition: none; }
}
```

For fixed-height rows, derive position from the row index. For variable rows, update bounds on pointer entry and relevant layout changes; do not animate coordinates in JavaScript.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
