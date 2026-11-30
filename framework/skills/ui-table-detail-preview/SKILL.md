---
name: ui-table-detail-preview
description: Show the selected record in an adjacent detail panel without navigating away from its table. Use only for an approved interface scope.
---

# Table Detail Preview

## Scope

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS for motion and existing project tokens.

## Reference observation

The invoice screen shows a persistent selected-row highlight and a light detail preview alongside the table. Switching records is not demonstrated; the behavior below is a proposed reusable interaction.

## Procedure

1. Keep a stable table and a named complementary detail region. Derive both from the same selected record ID. Do not use hover to change the actual selected record.
2. Use a native button or link in each row to open its details. If the table also supports row click, preserve keyboard access through that control and do not intercept nested links or buttons. Use a suitable state indicator, such as aria-pressed on a toggle button, only when its semantics apply. Do not add aria-selected to a native table row unless the chosen widget supports that state.
3. Retain table sort, filters, scroll and focus during record changes. If a user opens the detail explicitly, provide a logical focus policy; do not unexpectedly move focus for routine selection changes. Use a close button if the panel is dismissible.
4. Use CSS grid for adjacent regions when space permits. At smaller widths stack the detail below the table, or use an independently approved accessible drawer. Do not force a narrow table to overflow the page.
5. Render current authorized record data immediately; show an honest loading or error state if necessary. Cancel obsolete requests or ignore stale results. Keep the persistent selected highlight distinct from hover and focus.
6. Optionally animate the newly mounted detail content, not the table or all rows. Display final content immediately under reduced motion.

## Suggested CSS implementation

These values are tunable design defaults, not measured video properties.

**Timing and defaults:** 180 ms panel content entry; 6 px translation; 16 px gap; detail width 18–24rem, subject to project layout.

**Integration:** Use a .ui-table-detail layout with a scrollable .ui-table-region and a named .ui-detail-region. Apply .ui-detail-enter to the new detail content only. Add data-selected to the matching tr from actual state, and provide the control's accessible state separately.

```css
.ui-table-detail {
  display: grid;
  gap: var(--ui-detail-gap, 16px);
  grid-template-columns: minmax(0, 1fr);
}
.ui-table-region { min-inline-size: 0; overflow: auto; }
.ui-detail-region { min-inline-size: 0; }
@media (min-width: 64rem) {
  .ui-table-detail {
    grid-template-columns: minmax(0, 1fr)
      minmax(var(--ui-detail-min, 18rem), var(--ui-detail-max, 24rem));
  }
}
.ui-table-region tr[data-selected="true"] {
  background: var(--ui-table-selected-bg, rgb(128 128 128 / 20%));
}
.ui-detail-enter {
  animation: ui-detail-in var(--ui-motion-page, 180ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)) backwards;
}
@keyframes ui-detail-in {
  from { opacity: 0; translate: 0 var(--ui-detail-travel, 6px); }
  to { opacity: 1; translate: 0 0; }
}
.ui-detail-enter:focus-within { animation: none; }
@media (prefers-reduced-motion: reduce) {
  .ui-detail-enter { animation: none; }
}
```

The breakpoint is an example. Use the project's container or media query appropriate to the actual available space. Do not apply a fixed width to the entire table.

## Verification

Test keyboard and pointer selection, rapid changes, empty and unauthorized records, loading/errors, dismissal, selected row identification, sorting, focus retention, narrow layout, zoom and reduced motion. Record observed results through the approved project verification process.

## References

- [MDN: CSS animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
