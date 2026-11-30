---
name: ui-workflow-stage-board
description: Display workflow records in ordered stage columns with readable cards and contextual actions. Use only for an approved interface scope.
---

# Workflow Stage Board

## Scope and design intent

Provide an at-a-glance view of work distributed across meaningful process stages while preserving access to individual records.

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS and SVG for visual effects and reuse existing project tokens.

## Reference observation

The last video shows an onboarding workflow organized into horizontal columns with headings, record cards, status counts, progress indicators and contextual actions. Drag-and-drop and stage-change behavior are not established.

## Procedure

1. Define the approved ordered stages, allowed transitions, record card fields, counts, and action permissions. Render records according to authoritative workflow state. Do not move records between stages for cosmetic reasons.
2. Use a named region and heading for each stage; show its count and an explicit empty state when no records are present. Use lists of cards with readable titles and named actions. Keep card headings, status, metadata and controls consistent across columns.
3. Prefer CSS grid with a minimum useful column width. Scroll the board horizontally if necessary, with a keyboard-accessible scroll region where needed. Provide a stacked or list alternative on narrow screens when appropriate. Keep headings associated with their content.
4. Use an explicit authorized action to move a record; drag-and-drop is optional and must have an equivalent keyboard-accessible action if selected later. Do not imply that the video demonstrates drag behavior.
5. Preserve focus and scroll on updates. Show honest pending and failure states; reconcile the actual stage after a rejected transition. Counts must match their approved filter scope.
6. Optionally apply a short entry stagger to newly introduced columns or cards, not both by default. Do not delay actual data, actions, or layout. Disable the animation under reduced motion.

## Suggested CSS implementation

These values are configurable design defaults, not exact measurements from the reference.

**Timing and defaults:** 180 ms entry, 35 ms stagger capped at 240 ms; suggested 16px gap and 17rem minimum column width.

**Integration:** Use .ui-stage-board with semantic section elements .ui-stage-column, each with a heading and list of record cards. Set --ui-stage-count to the number of stages and --ui-index for newly introduced columns. Add data-entering only for the selected entry batch.

```css
.ui-stage-board {
  display: grid;
  grid-template-columns: repeat(var(--ui-stage-count, 1),
    minmax(var(--ui-stage-min, 17rem), 1fr));
  gap: var(--ui-stage-gap, 16px);
  overflow-x: auto;
  align-items: start;
}
.ui-stage-column { min-inline-size: 0; }
.ui-stage-column[data-entering="true"] {
  animation: ui-stage-in var(--ui-motion-page, 180ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1))
    min(calc(var(--ui-index, 0) * var(--ui-stagger-item, 35ms)),
        var(--ui-stagger-item-cap, 240ms)) backwards;
}
@keyframes ui-stage-in {
  from { opacity: 0; translate: 0 6px; }
  to { opacity: 1; translate: 0 0; }
}
.ui-stage-column:focus-within { animation: none; }
@media (prefers-reduced-motion: reduce) {
  .ui-stage-column[data-entering="true"] { animation: none; }
}
```

The grid assumes at least one stage. If none exists, render an empty board state instead. Select card and status effects separately.

## Verification

Check empty stages, actual counts, permitted and rejected stage changes, focus retention, narrow screens, horizontal scrolling, keyboard operation, long card titles, data refresh and reduced motion. Record observed results through the approved project verification process.

## References

- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
