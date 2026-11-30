---
name: ui-hierarchy-nested-cards
description: Show hierarchical containment by placing child cards within their parent containers. Use for approved web interfaces or static reporting output.
---

# Hierarchy Nested Cards

## Scope and design intent

Use when ownership and containment matter more than explicit connecting lines or numeric area. This is a nested-card layout, not a treemap unless area encodes values.

Use only for the selected component or report. Follow installed accessibility, security, coding and reporting requirements. These patterns are researched design proposals, not observations from the supplied file-browser screenshot. Do not install another skill or introduce a dependency automatically. Prefer CSS and SVG for rendering; use application or report-generation code for validated data and layout calculations.

## Design procedure

1. Define the root, direct children, order, labels and meaningful metadata. Validate hierarchy and authorization. Preserve actual depth with nested semantic sections or lists.
2. Render each parent as a clearly bounded card with a header, then a child-card grid or list inside it. Show direct children inside the correct parent and keep parent headings distinct from children. Do not make the whole parent clickable when it contains other controls.
3. Use consistent padding, border, gaps and neutral depth styling. Use responsive CSS grid or a single-column list. Cap decorative nesting complexity by using a breadcrumb and an explicit drill-down action for deep branches; never flatten hierarchy silently.
4. Show empty children, collapsed descendants and aggregate counts honestly. Use a separately approved disclosure if hiding children; preserve focus and selection. Do not use visual card size as a quantitative encoding unless a treemap is selected.

## Interactive web interface

Use nested headings and lists with named links/buttons for actions. For collapsible cards, use native disclosure or a named button and appropriate expanded state; keep hidden descendants out of focus. Use optional local 160ms fade or separately selected stagger, never a chain of delays for every depth. A deep hierarchy may use a focused subtree plus breadcrumbs.

## Static reporting output

Expand all branches in the approved report scope or explicitly mark excluded branches with counts and an appendix. Use headings, nested sections and card grouping; prefer normal-flow layout and readable text to fixed-height boxes. Split oversized parent containers at child boundaries, repeat ancestor headings on continuation pages, and avoid clipping or shrinking entire nested groups to fit. Print borders must remain distinguishable without background fills.

For all report formats, use a static layout from the same authorized data model. Remove interactive-only affordances and animations. Apply the project's print/export and accessibility requirements; include a meaningful caption, structured text equivalent for complex diagrams, and explicit scope. Verify the actual generated output, not just the browser preview. Do not claim PDF tagging or accessibility compliance without testing.

## Suggested CSS implementation

**Timing and defaults:** Static by default; optional 160ms entry, ease-out. Suggested radius 8px, parent padding 12px, child gap 12px, border 1px, child min width 14rem. Values are configurable design defaults, not reference measurements.

**Integration:** Use .ui-nested-card on a semantic section with a heading and .ui-nested-children on the nested list or container. Each direct child has its own section/card; do not use CSS grid to imply relationships absent from the DOM.

```css
.ui-nested-card {
  padding: var(--nested-card-padding, 12px);
  border: var(--nested-card-border-width, 1px) solid
    var(--nested-card-border, #64748b);
  border-radius: var(--nested-card-radius, 8px);
  background: var(--nested-card-bg, transparent);
}
.ui-nested-children {
  display: grid;
  grid-template-columns: repeat(auto-fit,
    minmax(min(100%, var(--nested-child-min, 14rem)), 1fr));
  gap: var(--nested-card-gap, 12px);
  padding: 0;
  margin-block-start: var(--nested-card-gap, 12px);
}
@media print {
  .ui-nested-children { display: block; }
  .ui-nested-card {
    background: none;
    border-color: #555;
    break-inside: auto;
  }
  .ui-nested-card > :is(h2, h3, h4) { break-after: avoid; }
  .ui-nested-children > * { margin-block: 8px; }
}
```

## Verification

Test deep nesting, many children, empty groups, responsive layout, heading and list semantics, nested interactive controls, focus recovery, and printed hierarchy across page breaks. Record actual checks and unresolved limitations. Verify that static output contains the intended final data and no hidden entry-animation state.

## References

- [W3C: Complex images](https://www.w3.org/WAI/tutorials/images/complex/)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
