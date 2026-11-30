---
name: ui-surface-glass
description: Create a translucent glass-like surface with an optional backdrop filter and a readable opaque fallback. Use only for an approved interface scope.
---

# Surface Glass

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The second sidebar uses a translucent dark surface over a blue and purple background. The background remains visible through the panel and subtle borders separate regions. The video does not establish the actual blur implementation, opacity, or CSS values.

## Procedure

1. Identify the surface boundary and the content behind it. Use a translucent background color from the project palette and a subtle border. Keep the opacity on the surface background, not on the entire container or its text.
2. If supported and approved, apply a bounded backdrop blur to the surface. Use project tokens for tint, opacity, border, radius, and blur. Suggested starting values for a dark theme are a dark tint at 65 percent opacity and a 12 px backdrop blur; adjust against representative backgrounds.
3. Define an opaque, readable fallback before adding the enhanced treatment. Use feature detection for unsupported backdrop filters. Do not depend on blur for text contrast or meaningful borders.
4. Verify contrast against the lightest, darkest, and busiest expected backgrounds. Increase tint opacity or use an opaque surface if needed. Preserve visible focus, control boundaries, and forced-colors compatibility.
5. Avoid nested backdrop filters or unnecessary full-screen blur. Check rendering performance on the supported device classes. Do not animate blur or add motion as part of this skill.
6. Keep the surface independent of navigation, hover, and disclosure skills. Apply the project's approved alternative if transparency is disabled or the environment cannot render it reliably.

## Verification

Test against representative light, dark, and high-detail backgrounds. Check contrast, focus indicators, fallback without backdrop-filter, forced colors, responsive layout, and rendering performance. Verify that content opacity is unaffected.
Record observed results through the approved project verification process.

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** Static surface; no motion. Suggested dark tint 65%, backdrop blur 12px, border 1px.

**Integration:** Set an opaque theme background first; enhance only where backdrop-filter is supported. Verify actual text and control contrast for each background.

```css
.ui-glass {
  background: var(--ui-glass-fallback, #182433);
  color: var(--ui-glass-text, #fff);
  border: var(--ui-glass-border-width, 1px) solid
    var(--ui-glass-border, rgb(255 255 255 / 18%));
  border-radius: var(--ui-glass-radius, 12px);
}
@supports (backdrop-filter: blur(1px)) {
  .ui-glass {
    background: var(--ui-glass-tint, rgb(24 36 51 / 65%));
    backdrop-filter: blur(var(--ui-glass-blur, 12px));
  }
}
@media (prefers-reduced-transparency: reduce) {
  .ui-glass { background: var(--ui-glass-fallback, #182433); backdrop-filter: none; }
}
@media (forced-colors: active) {
  .ui-glass { background: Canvas; color: CanvasText; border-color: CanvasText; backdrop-filter: none; }
}
```

The transparency preference is an enhancement; preserve a project-level opaque option where browser support is absent. Never animate backdrop blur.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)

## Optional luminous edge combination

When separately selected, `ui-surface-luminous-border` adds a restrained illuminated rim with CSS borders and inset highlights. Glass remains usable without it. Preserve the opaque fallback, text contrast, and independent focus indicators.
