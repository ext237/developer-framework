---
name: ui-hierarchy-tree-table
description: Display hierarchical records as expandable indented rows in a tree view or multi-column treegrid. Use only for an approved interface scope.
---

# Hierarchy Tree Table

## Scope and design intent

Use this pattern to browse deep hierarchies while preserving a familiar compact row layout. Keep the hierarchy independent of domain: folders, tasks, accounts, departments and other parent-child records can use the same presentation.

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS and SVG for visual effects and reuse existing project tokens.

## Reference observation

The supplied file-browser screenshot shows a Name header, full-width alternating row backgrounds, folder icons, expand/collapse chevrons, nested indentation, and one blue selected row. The hierarchy includes root, etc, NetworkManager, dispatcher.d and their descendants. No connector lines are visible. This is a single-column tree presentation; a multi-column treegrid is a related proposed variant. The still image does not establish keyboard behavior or motion.

## Procedure

1. Choose the interaction model before choosing markup. For a simple one-column interactive tree, use the W3C tree view pattern (tree, treeitem and group), or an accessible nested disclosure list if composite keyboard navigation is not needed. For multiple data columns with cell or row navigation, use the treegrid pattern with the full corresponding keyboard model. For a simple read-only table with disclosure buttons, native table semantics and normal tab navigation can be preferable. Do not add treegrid roles solely for appearance.
2. Render the approved hierarchy in depth-first visible order. Derive the depth, parent, sibling order, has-children flag, expanded state and stable row ID from the real data. Do not indent by guessing from the previous visible row. For asynchronous children, distinguish unknown, loading, empty and error states; do not show an expansion control for a known leaf.
3. Place the hierarchy in the first (Name) column. Reserve a fixed disclosure slot at every depth, then an icon slot, then the label. Align labels at the same depth even when some rows have no children. Use the chevron orientation to indicate expanded/collapsed state and optional open/closed folder icons for file-like data. Use suitable object icons for other domains. Indent only the hierarchy column; keep any secondary columns aligned.
4. Make the row highlight extend across the entire row, not just the label. Keep selection independent of expansion, hover and keyboard focus. Use stable record IDs and the appropriate selection or current-state semantics for the chosen widget. If alternating stripes are selected, apply them by visible row order; the selected row overrides the stripe. Keep a visible focus indicator and sufficient text contrast in every state.
5. Match the chosen keyboard pattern. For a tree view, Up/Down move between visible items; Right expands a closed parent or moves to its first child, Left collapses an open parent or moves to its parent, Home/End move to first/last visible item, and Enter/Space perform the approved activation/selection behavior. Support type-ahead when applicable. For a treegrid, follow the APG row/cell focus model chosen for the component, including cell movement and expansion. For a native disclosure table, retain normal Tab navigation and named native buttons; do not simulate tree keyboard shortcuts unless the full composite model is implemented.
6. On collapse, return focus from a hidden descendant to its controlling parent before removing or hiding descendants. Keep the actual selection according to the approved policy; if a selected descendant is hidden, reveal its ancestor path or clearly communicate that selection is outside the visible subtree. On load, preserve expansion and selection only within approved scope and permissions. Do not infer authorization from whether a parent is visible.
7. Keep headers and columns stable. Allow vertical scrolling and horizontal overflow inside the component where needed. Provide accessible full labels when truncation is necessary. For very deep trees, choose an approved indentation cap or horizontal scroll without losing the semantic depth. Do not silently drop ancestors or move records between parents when sorting. Sort siblings by the selected key and preserve parent-before-descendant order; for filtering, define whether matching ancestors or descendants remain visible.
8. Default to immediate expansion of the visible row set. Optional chevron rotation uses CSS; optional child-entry opacity can use the independently selected staggered row skill only for newly visible rows. Do not animate table height using guessed maximums. For large data, use lazy loading or virtualization only with accessible focus, position and count behavior. Respect reduced motion.

## Suggested CSS implementation

These values are configurable design defaults, not exact measurements from the reference.

**Timing and defaults:** Static row presentation by default; 160 ms chevron rotation if selected. Suggested row minimum 36px, depth indentation 20px, disclosure and icon slots 20px, row gap 6px, inline padding 8px. These are starting values, not screenshot measurements.

**Integration:** Example: render .ui-hierarchy as the chosen semantic tree/table widget. Use .ui-hierarchy-row on each tree item or table row; in a real table the row itself remains display: table-row. Put .ui-hierarchy-name inside the first cell or tree item row wrapper, assign --ui-depth to the zero-based visible record depth, and set data-selected on the actual selected row. Use an empty decorative disclosure slot for leaves, not a disabled fake button. When using a composite tree with treeitem focus, the chevron can be a decorative indicator driven by the treeitem's expanded state; when using a native disclosure list/table, use a real named button and bind aria-expanded to it. Place aria-expanded only on actual parent nodes or their controlling buttons as appropriate. Use SVG icons with decorative semantics when the adjacent text supplies the name.

```css
.ui-hierarchy {
  --ui-hierarchy-indent: 20px;
  --ui-hierarchy-row-min: 36px;
  --ui-hierarchy-slot: 20px;
  --ui-hierarchy-gap: 6px;
  --ui-hierarchy-padding: 8px;
  --ui-hierarchy-stripe: rgb(128 128 128 / 6%);
  --ui-hierarchy-selected-bg: #075eb5;
  --ui-hierarchy-selected-text: #fff;
}
.ui-hierarchy-row[data-stripe="odd"] {
  background: var(--ui-hierarchy-stripe);
}
.ui-hierarchy-row[data-selected="true"] {
  background: var(--ui-hierarchy-selected-bg);
  color: var(--ui-hierarchy-selected-text);
}
.ui-hierarchy-name {
  display: flex;
  align-items: center;
  min-block-size: var(--ui-hierarchy-row-min);
  gap: var(--ui-hierarchy-gap);
  padding-inline-start: calc(var(--ui-hierarchy-padding) +
    var(--ui-depth, 0) * var(--ui-hierarchy-indent));
  padding-inline-end: var(--ui-hierarchy-padding);
}
.ui-hierarchy-slot {
  flex: 0 0 var(--ui-hierarchy-slot);
  display: inline-grid;
  place-items: center;
}
.ui-hierarchy-label { min-inline-size: 0; }
.ui-hierarchy-chevron {
  display: inline-flex;
  transition: rotate var(--ui-chevron-duration, 160ms)
    var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1));
}
.ui-hierarchy-chevron:dir(rtl) { rotate: 180deg; }
.ui-hierarchy-name[data-expanded="true"] .ui-hierarchy-chevron {
  rotate: 90deg;
}
.ui-hierarchy-row:focus-visible,
.ui-hierarchy-name :focus-visible {
  outline: 2px solid var(--ui-focus-color, currentColor);
  outline-offset: -2px;
}
@media (prefers-reduced-motion: reduce) {
  .ui-hierarchy-chevron { transition: none; }
}
@media (forced-colors: active) {
  .ui-hierarchy-row[data-selected="true"] {
    background: Highlight;
    color: HighlightText;
    forced-color-adjust: none;
  }
}
```

Use a right-facing chevron SVG as the base icon. For a native table with striped rows, ensure cell backgrounds do not cover the selected row's background. Keep the selected row text and icons legible; use currentColor for decorative icon strokes. The CSS only defines visual layout; the selected semantic and keyboard implementation is mandatory for the chosen widget. Connector lines are an independently selectable design technique; the screenshot does not require them. Do not automatically add tree diagram, drag-and-drop, multi-select, or editing behavior.

## Verification

Test root and leaf records, multiple depth levels, collapsed ancestors, parent and child selection, keyboard navigation for the chosen semantic pattern, focus recovery, lazy loading errors, empty results, sibling sorting, hierarchy-preserving filtering, stripes, high contrast, zoom, long names, right-to-left layout, scrolling, multiple columns, and reduced motion. Check all visible rows against the actual hierarchy and verify authorized access independently. Record observed results through the approved project verification process.

## References

- [W3C: Tree View Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/)
- [W3C: Treegrid Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/)
- [W3C: Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)

## Static reporting output

Use the same approved hierarchy and sibling ordering for web and report views. Render a native table or nested outline with an explicit Name header and selected data columns. Expand all authorized branches in the approved report scope or mark omitted/collapsed branches with counts and an appendix. Replace chevrons, selection highlights and action controls with static hierarchy indicators and meaningful labels. Repeat column headers on continuation pages, preserve ancestor context when a branch crosses a page, and keep indentation readable. Do not rely on color, hover, expansion, or horizontal scrolling in the report. For very deep hierarchies, include an explicit ancestor path column or split by named subtrees. Keep text selectable and provide the actual structured hierarchy. Test the generated output for page breaks, repeated headers, contrast, accessible structure where supported, and completeness.

```css
@media print {
  .ui-hierarchy { overflow: visible; }
  .ui-hierarchy thead { display: table-header-group; }
  .ui-hierarchy tr { break-inside: avoid; }
  .ui-hierarchy-chevron, .ui-hierarchy-action { display: none; }
  .ui-hierarchy-row[data-selected="true"] {
    background: none;
    color: inherit;
  }
}
```

Apply print styles only to the static report representation. Generate the approved expanded row set before export rather than trying to use CSS to reveal unrendered data.
