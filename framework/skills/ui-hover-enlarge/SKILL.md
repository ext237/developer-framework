---
name: ui-hover-enlarge
description: Add optional subtle icon or text enlargement to controls without resizing their hit area. Use only for an approved interface scope.
---

# Hover Enlarge

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The compact navigation shows a localized enlargement of the active or pointed-at icon area. The exact trigger and scale cannot be established from the recording.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Select the approved icon or text part to enlarge. Keep the outer interactive control and hit area fixed.
2. Apply a small transform scale to the inner content on supported hover; use project motion and scale tokens. Keep the content legible and prevent overlap or clipping.
3. Do not animate layout dimensions or font size. Keep focus, selection, and disabled states independent.
4. Keep text enlargement optional and omit it if readability or truncation is affected. Do not infer a selection change from pointer movement.
5. Disable the transform under reduced motion. Preserve visible feedback without movement.

## Verification

Test pointer entry and exit, rapid movement, keyboard focus, touch, zoom, text clipping, and reduced motion. Verify the hit area remains stable.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 120 ms, decelerate curve; scale 1.06.

**Integration:** Wrap the icon or optional text in .ui-enlarge-content. Keep the outer button dimensions and focus outline unchanged.

```css
.ui-enlarge-content {
  display: inline-block;
  transition: transform var(--ui-motion-fast, 120ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1));
}
@media (hover: hover) {
  .ui-enlarge:not(:disabled):not([aria-disabled="true"]):hover
  .ui-enlarge-content {
    transform: scale(var(--ui-hover-scale, 1.06));
  }
}
@media (prefers-reduced-motion: reduce) {
  .ui-enlarge-content { transition: none; transform: none !important; }
}
```

Never scale the interactive hit area. Use the project spacing budget to prevent collisions.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
