---
name: ui-hierarchy-miller-columns
description: Browse a hierarchy through adjacent columns, each displaying children of the selected item in the previous column. Use for approved web interfaces or static reporting output.
---

# Hierarchy Miller Columns

## Scope and design intent

Use for drilling into a single ancestor path while keeping sibling alternatives visible, similar to a column-mode file browser. It shows a focused branch, not an entire hierarchy at once.

Use only for the selected component or report. Follow installed accessibility, security, coding and reporting requirements. These patterns are researched design proposals, not observations from the supplied file-browser screenshot. Do not install another skill or introduce a dependency automatically. Prefer CSS and SVG for rendering; use application or report-generation code for validated data and layout calculations.

## Design procedure

1. Represent the current path as ordered stable IDs from the root to the selected node. Each column lists siblings at its level. On selection in column k, replace downstream columns with the chosen item's children and truncate obsolete path entries. Do not retain stale children when an ancestor changes.
2. Label each column with its parent and expose selected state appropriately. Use native lists and named buttons/links by default; if choosing listbox semantics, implement its complete keyboard model and avoid nested interactive controls in options. Distinguish selection of a branch from opening a leaf or committing a destination.
3. Use equal or bounded column widths, independent vertical scroll and an overall horizontal scroll when necessary. Keep the newest column visible on deliberate drill-down without unexpectedly shifting focus on hover. Provide breadcrumbs and a back control for narrow screens; do not require horizontal swipes.
4. Use clear indicators for known child branches, loading and empty states. Cancel or ignore obsolete requests, verify authorization, and preserve stable focus if a downstream column disappears. Offer a visible way to return to an ancestor.

## Interactive web interface

Render semantic sections with headings and lists; use keyboard-accessible item controls, and offer a logical way to move focus to newly loaded columns. Maintain one source of truth for path and selection. Optional 160ms entry on a newly created column only; do not animate all columns on every selection. Provide an alternative single-column drill-down on narrow screens.

## Static reporting output

A static Miller-column report is a path snapshot, not an interactive browser. Show the selected path with each level's visible siblings and clearly mark the chosen item; include root, scope and date. For a full hierarchy report use a tree table or outline instead, or publish separate labeled path snapshots. On narrow pages convert to stacked labeled level sections; never clip columns or require scroll. Include exact path text.

For all report formats, use a static layout from the same authorized data model. Remove interactive-only affordances and animations. Apply the project's print/export and accessibility requirements; include a meaningful caption, structured text equivalent for complex diagrams, and explicit scope. Verify the actual generated output, not just the browser preview. Do not claim PDF tagging or accessibility compliance without testing.

## Suggested CSS implementation

**Timing and defaults:** Static by default; optional 160ms entry, ease-out; column width 15rem, padding 8px, row minimum 36px, 1px dividers. Values are configurable design defaults, not reference measurements.

**Integration:** Use .ui-miller-browser containing semantic .ui-miller-column sections with lists; apply data-selected to the selected item and expose its state on the actual control as appropriate. Use data-entering only on a newly inserted column. The print example intentionally stacks levels.

```css
.ui-miller-browser {
  display: grid;
  grid-auto-flow: column;
  grid-auto-columns: var(--miller-column-width, 15rem);
  overflow-x: auto;
  align-items: stretch;
}
.ui-miller-column {
  min-inline-size: 0;
  max-block-size: var(--miller-column-max, 32rem);
  overflow-y: auto;
  padding: var(--miller-padding, 8px);
  border-inline-end: 1px solid var(--miller-divider, #64748b);
}
.ui-miller-item {
  min-block-size: var(--miller-row-min, 36px);
  display: flex;
  align-items: center;
}
.ui-miller-item[data-selected="true"] {
  background: var(--miller-selected-bg, #075eb5);
  color: var(--miller-selected-fg, #fff);
}
.ui-miller-column[data-entering="true"] {
  animation: ui-miller-in var(--ui-motion-enter, 160ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)) backwards;
}
@keyframes ui-miller-in { from { opacity: 0; } to { opacity: 1; } }
.ui-miller-column:focus-within { animation: none; }
@media (prefers-reduced-motion: reduce), print {
  .ui-miller-column[data-entering="true"] { animation: none; }
}
@media print {
  .ui-miller-browser { display: block; overflow: visible; }
  .ui-miller-column { max-block-size: none; overflow: visible; }
  .ui-miller-item[data-selected="true"] {
    background: none; color: #111; font-weight: bold;
    border: 1px solid #555;
  }
}
```

## Verification

Test ancestor changes, stale responses, leaves, empty and loading states, focus, keyboard navigation, scroll, narrow fallback, RTL, path accuracy, report snapshot and print overflow. Record actual checks and unresolved limitations. Verify that static output contains the intended final data and no hidden entry-animation state.

## References

- [Apple Human Interface Guidelines: Column views](https://developer.apple.com/design/human-interface-guidelines/column-views)
- [W3C: Complex images](https://www.w3.org/WAI/tutorials/images/complex/)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
