---
name: ui-table-staggered-rows
description: Reveal native table rows in a short overlapping sequence while preserving table structure. Use only for an approved interface scope.
---

# Table Staggered Rows

## Scope

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS for motion and existing project tokens.

## Reference observation

The invoice view shows the table header and filter area before the data rows progressively become visible. Client icons and status labels appear with their rows. Sampled frames do not establish exact delays.

## Procedure

1. Use native table, thead, tbody, tr, th and td semantics for tabular data. Keep column widths, header associations, sorting controls, and row geometry intact throughout the reveal.
2. Render the actual rows and their data immediately. Apply entry animation to cells in a row with the same row index. Keep the header, filters and selected-row state stationary.
3. Set indexes in the displayed sort order for a newly introduced batch. Do not replay every row on a routine sort, filter, pagination or data update unless the owner explicitly selects that behavior. Never animate placeholder values as if they were actual data.
4. Use overlapping opacity transitions with a capped delay. Avoid transforms on table rows or changing their display type. Reveal a row immediately when focus enters it. Keep stable hit areas.
5. Display all rows immediately under reduced motion. For virtualization, animate only a newly introduced visible batch, not every scroll event.

## Suggested CSS implementation

These values are tunable design defaults, not measured video properties.

**Timing and defaults:** 180 ms duration; 30 ms stagger per row; 180 ms maximum delay; decelerating easing. Five rows start at 0, 30, 60, 90 and 120 ms; the last ends at 300 ms.

**Integration:** Add .ui-table-enter to the tbody only for the chosen entry batch. Assign --ui-row-index to each entering tr and the data-entering attribute to those rows. Each cell inherits the same index. Do not apply the entry state to headers or reused rows.

```css
.ui-table-enter > tr[data-entering="true"] > td,
.ui-table-enter > tr[data-entering="true"] > th {
  animation: ui-table-row-in var(--ui-motion-page, 180ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1))
    min(calc(var(--ui-row-index, 0) * var(--ui-stagger-row, 30ms)),
        var(--ui-stagger-row-cap, 180ms)) backwards;
}
@keyframes ui-table-row-in {
  from { opacity: 0; }
  to { opacity: 1; }
}
.ui-table-enter > tr[data-entering="true"]:focus-within > :is(td, th) {
  animation: none;
}
@media (prefers-reduced-motion: reduce) {
  .ui-table-enter > tr[data-entering="true"] > :is(td, th) {
    animation: none;
  }
}
```

Use opacity on cell contents instead if fading cell backgrounds or borders harms readability or the table uses sticky cells. Keep selection styling on the actual row independent of the entry effect.

## Verification

Test initial entry, short and large tables, keyboard focus during entry, sticky headers, column alignment, horizontal scrolling, sorting, filtering, virtualization, empty states and reduced motion. Verify that the final values and row order are correct. Record observed results through the approved project verification process.

## References

- [MDN: CSS animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
