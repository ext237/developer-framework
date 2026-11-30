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
