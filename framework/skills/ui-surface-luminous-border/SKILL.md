---
name: ui-surface-luminous-border
description: Add a restrained illuminated edge to a panel or control using CSS borders and inset highlights. Use only for an approved interface scope.
---

# Surface Luminous Border

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The recording shows a rounded translucent sidebar with a brighter rim, soft inset highlights, and subtle illuminated edges around some controls. Bright background streaks cross the surface. The recording does not establish whether illumination comes from the panel styling, the background, or both. The following technique recreates the rim, not the moving background.

## Procedure

1. Define the surface boundary, radius, and existing background. Apply a thin, visible border with a restrained inset highlight and an optional soft exterior glow. Choose colors based on the approved theme rather than copying the video's warm palette.
2. Prefer CSS border and layered box-shadow. Use an optional decorative gradient overlay only if needed and keep it out of pointer hit testing. Do not reduce opacity of the entire panel or use the glow to provide text contrast.
3. Keep the luminous effect independent of glass surfaces, hover, selection, and focus. Do not make an active state identifiable only by brightness or glow. Preserve the project's visible focus outline, control boundaries, and readable contrast.
4. Use static illumination by default. If an independently approved hover or selection effect varies the rim, change only the small local surface and prefer a fade of a decorative overlay; do not animate expensive blur, full-panel shadows, or the background by default.
5. Provide a normal border fallback in forced colors and when visual complexity is undesirable. Avoid excessive glow on nested surfaces. Verify rendering performance on supported devices.

## Suggested CSS implementation

These values are design starting points, not exact measurements. Reuse project tokens. CSS handles visual changes; application code handles real state, permissions, and focus where needed.

**Timing and defaults:** Static by default; no animation. Suggested radius 12px, border 1px, inset highlight 1px, inset softness 8px, outer glow 12px. An independently approved local hover fade may use 120 ms standard easing.

**Integration:** Apply to an existing panel without changing its background. The example uses layered inset and exterior shadows with an actual border. Tune the color tokens for the theme and surface. Merge with the component's existing shadow or elevation tokens instead of overwriting required visual states.

```css
.ui-luminous-surface {
  --ui-rim-radius: 12px;
  --ui-rim-width: 1px;
  --ui-rim-color: rgb(255 255 255 / 30%);
  --ui-rim-highlight: rgb(255 255 255 / 22%);
  --ui-rim-inner-glow: rgb(255 255 255 / 8%);
  --ui-rim-outer-glow: rgb(255 180 120 / 12%);
  border: var(--ui-rim-width) solid var(--ui-rim-color);
  border-radius: var(--ui-rim-radius);
  box-shadow:
    inset 0 1px 0 var(--ui-rim-highlight),
    inset 0 0 var(--ui-rim-inner-blur, 8px) var(--ui-rim-inner-glow),
    0 0 var(--ui-rim-outer-blur, 12px) var(--ui-rim-outer-glow);
}
@media (forced-colors: active) {
  .ui-luminous-surface {
    border-color: CanvasText;
    box-shadow: none;
  }
}
```

Keep this skill static, so no reduced-motion override is needed. If a separate selected skill adds motion, apply its reduced-motion alternative. Where the rim is merely decorative, preserve the actual focus and selection indicators separately. This skill does not require backdrop-filter or a JavaScript rendering layer.

## Verification

Check the rim on light, dark, opaque, and glass backgrounds, nested panels, high contrast, zoom, clipping, focus outlines, selected and disabled controls, and rendering performance. Confirm the decorative glow does not obscure control boundaries or alter layout unexpectedly. Record observed results through the approved project verification process.

## References

- [MDN: box-shadow](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow)
- [MDN: forced-colors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/forced-colors)
