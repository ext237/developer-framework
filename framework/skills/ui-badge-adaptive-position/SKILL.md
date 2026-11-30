---
name: ui-badge-adaptive-position
description: Keep notification badges associated with their controls while adapting their placement to compact and expanded layouts. Use only for an approved interface scope.
---

# Badge Adaptive Position

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The compact sidebar shows small blue dots beside the message and notification icons. The exact expanded badge placement and behavior are not established by the recording. The expanded placement below is a reusable design option.

## Procedure

1. Define the notification state and its owning control from application data. Use the same state and accessible notification meaning in compact and expanded modes.
2. In compact mode, position a small dot or approved count near the icon's logical upper end. Keep it inside the control's available bounds without obscuring the icon or its focus outline.
3. In expanded mode, place the indicator beside the label or at the logical trailing edge of the row, according to the approved design. Use logical CSS properties for right-to-left layouts. Keep one badge per notification state; do not display duplicate indicators during transitions.
4. Use project tokens for badge size, spacing, color, and optional count typography. For count badges, define overflow formatting. Reserve sufficient space for text and counts.
5. Provide an accessible name or description for meaningful notification status. Do not rely on color alone for essential information. Do not announce every layout change as a new notification.
6. Update the position from the actual expansion state. Optional movement uses an independently selected transition skill. Under reduced motion, reposition immediately. Do not make a decorative badge focusable or clickable unless it is an approved separate action.

## Verification

Test unread and read states in both layouts, rapid expansion and collapse, long labels, large counts, zoom, right-to-left layout, keyboard focus, screen-reader output, and reduced motion. Verify that the badge follows its owning control and does not change the notification state.
Record observed results through the approved project verification process.

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** Immediate reposition by default; optional independent indicator transition 180 ms; dot 8px.

**Integration:** Use one dot inside its owning row, with a named control and accessible unread status. This example assumes a dot, not a count; count badges need a variable width. Use a state attribute on the row.

```css
.ui-badge-row { position: relative; }
.ui-badge-dot {
  position: absolute;
  inset-block-start: var(--ui-badge-offset, 4px);
  inset-inline-end: var(--ui-badge-offset, 4px);
  inline-size: var(--ui-badge-size, 8px);
  block-size: var(--ui-badge-size, 8px);
  border-radius: 50%;
  background: var(--ui-badge-color, #2563eb);
  pointer-events: none;
}
.ui-badge-row[data-expanded="true"] .ui-badge-dot {
  inset-block-start: 50%;
  inset-inline-end: var(--ui-badge-expanded-offset, 12px);
  translate: 0 -50%;
}
```

This static layout needs no reduced-motion override. If animated positioning is selected, use the separate coordinated or sliding technique and provide its reduced-motion override.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
