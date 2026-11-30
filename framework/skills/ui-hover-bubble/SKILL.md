---
name: ui-hover-bubble
description: Add optional rounded hover backgrounds to compact controls without changing their layout. Use only for an approved interface scope.
---

# Hover Bubble

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The compact rail displays rounded backgrounds around individual icons, including the selected control. Use the visual idea without treating hover as selection.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Reserve a stable hit area for each control. Add a rounded decorative background inside it.
2. Apply the background on supported pointer hover and provide distinct keyboard focus feedback. Use project color, radius, and motion tokens.
3. Keep the current, pressed, disabled, and focus states distinguishable. Do not change application state on hover.
4. Keep the decoration out of hit testing and accessibility semantics. Do not rely on hover for labels or necessary actions.
5. Use an immediate background change when reduced motion is requested.

## Verification

Test pointer entry and exit, keyboard focus, touch, disabled and selected states. Verify that targets do not shift or obscure neighbors.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 120 ms, standard curve; default radius 999px.

**Integration:** Apply to a named icon control with a fixed hit area. Use a decorative pseudo-element behind the contents. The hover color is a theme token and focus is a separate visible outline.

```css
.ui-bubble {
  position: relative;
  isolation: isolate;
}
.ui-bubble::before {
  content: "";
  position: absolute;
  inset: var(--ui-bubble-inset, 2px);
  border-radius: var(--ui-bubble-radius, 999px);
  background: var(--ui-hover-bg, rgb(128 128 128 / 18%));
  opacity: 0;
  pointer-events: none;
  z-index: -1;
  transition: opacity var(--ui-motion-fast, 120ms)
    var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1));
}
@media (hover: hover) {
  .ui-bubble:not(:disabled):not([aria-disabled="true"]):hover::before { opacity: 1; }
}
@media (prefers-reduced-motion: reduce) {
  .ui-bubble::before { transition: none; }
}
```

Keep the existing focus outline and persistent selected style; choose a hover token that distinguishes the two.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
