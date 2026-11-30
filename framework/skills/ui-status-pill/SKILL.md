---
name: ui-status-pill
description: Present concise textual status values using compact themed pills with optional indicator dots. Use only for an approved interface scope.
---

# Status Pill

## Scope

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS for motion and existing project tokens.

## Reference observation

The invoice rows show differently colored compact status labels. The recording does not establish the color mapping or exact pill dimensions.

## Procedure

1. Define status names from actual domain state. Map each supported status to a project semantic color token and readable text. Provide a neutral fallback for unknown states.
2. Keep the visible text authoritative; never communicate status through color alone. A decorative dot may supplement the text but must not have separate accessibility semantics.
3. Use a compact inline-flex surface, logical spacing and rounded ends. Allow labels to grow or wrap where appropriate. Do not make static status labels buttons or focusable.
4. Preserve text contrast and the status meaning in forced colors, dark mode and high zoom. Do not animate every pill independently when the containing row already has an entrance effect.
5. If status changes, update the text immediately. An independently selected local feedback effect may fade a decorative background, without delaying the actual status.

## Suggested CSS implementation

These values are tunable design defaults, not measured video properties.

**Timing and defaults:** Static by default; 999px radius, 6px dot, 4px gap, 2px block and 8px inline padding. Optional local color transition 120 ms if separately selected.

**Integration:** Render text in a span.ui-status-pill and set data-status from a controlled domain mapping. The pseudo-element dot is optional; remove it for text-only pills. Example palette is illustrative and must be checked against the actual theme.

```css
.ui-status-pill {
  --ui-status-bg: #e5e7eb;
  --ui-status-fg: #374151;
  display: inline-flex;
  align-items: center;
  gap: var(--ui-status-gap, 4px);
  padding: var(--ui-status-padding-block, 2px)
    var(--ui-status-padding-inline, 8px);
  border-radius: var(--ui-status-radius, 999px);
  background: var(--ui-status-bg);
  color: var(--ui-status-fg);
  font-size: var(--ui-status-font-size, .75rem);
  line-height: 1.4;
}
.ui-status-pill[data-status="success"] {
  --ui-status-bg: var(--ui-status-success-bg, #dcfce7);
  --ui-status-fg: var(--ui-status-success-fg, #166534);
}
.ui-status-pill[data-status="warning"] {
  --ui-status-bg: var(--ui-status-warning-bg, #fef3c7);
  --ui-status-fg: var(--ui-status-warning-fg, #92400e);
}
.ui-status-pill[data-status="error"] {
  --ui-status-bg: var(--ui-status-error-bg, #fee2e2);
  --ui-status-fg: var(--ui-status-error-fg, #991b1b);
}
.ui-status-pill::before {
  content: "";
  inline-size: var(--ui-status-dot, 6px);
  block-size: var(--ui-status-dot, 6px);
  border-radius: 50%;
  background: currentColor;
  flex: none;
}
@media (forced-colors: active) {
  .ui-status-pill {
    color: CanvasText;
    background: Canvas;
    outline: 1px solid CanvasText;
  }
}
```

Do not use a live region on every table status. If a meaningful asynchronous change requires an announcement, use the application's approved notification mechanism. Static pills need no reduced-motion override.

## Verification

Test every actual status, unknown values, long/localized labels, contrast, forced colors, narrow columns, zoom, screen readers, and changes to actual status. Verify the status remains understandable without color. Record observed results through the approved project verification process.

## References

- [MDN: CSS animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
