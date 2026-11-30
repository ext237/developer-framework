---
name: ui-hierarchy-organizational-chart
description: Display reporting or ownership relationships using top-down cards grouped by organizational level. Use for approved web interfaces or static reporting output.
---

# Hierarchy Organizational Chart

## Scope and design intent

Use when reporting lines, positions and organizational units are the main information. Unlike a generic tree, this pattern emphasizes role labels, reporting tiers and unit context.

Use only for the selected component or report. Follow installed accessibility, security, coding and reporting requirements. These patterns are researched design proposals, not observations from the supplied file-browser screenshot. Do not install another skill or introduce a dependency automatically. Prefer CSS and SVG for rendering; use application or report-generation code for validated data and layout calculations.

## Design procedure

1. Define which relationship is displayed, such as direct manager or unit ownership, and what date and scope it represents. Use approved role, unit and optional person information. Do not infer management from card proximity. Represent multiple managers or dotted-line relationships as separately defined cross-links only when explicitly supported; never pretend they form a simple tree.
2. Position the root at the top, align nodes at equivalent depths, and center each parent above its own child group. Allocate subtree width before positioning parents; use reserved card dimensions or measured bounds. Keep sibling ordering deterministic. Draw vertical drops and horizontal sibling buses behind cards; use clear branches and avoid crossing unrelated lines. Use a generic node-link layout for unequal or very deep trees if necessary.
3. Use role/title as primary text and name/unit as secondary text according to the report purpose. Reserve space for optional vacancy labels, avatars or counts. Keep card dimensions consistent where practical. Use text to distinguish vacant, acting, external, and other approved states; a dashed connector requires an explanatory legend.
4. Keep direct reporting separate from grouping, selection and focus. Avoid decorative links that suggest unauthorized relationships. Include visible legend where nonstandard edge styles are used.

## Interactive web interface

Render actionable cards with native links or buttons and accessible names. Provide a structured outline of roles/reporting relationships; support keyboard navigation through the outline and a search or ancestor path for deep organizations. Optional expansion of business units must preserve actual selected state. Avoid hover-only contact details. CSS can implement small known hierarchies; use an approved layout calculation with SVG connectors for arbitrary organizations. Keep layout stable during changes and use only optional short local fades.

## Static reporting output

Show the organization's name, as-of date, scope, relationship legend and meaningful role labels. Exclude private contact details unless authorized. Use vector output and landscape when necessary. Break large charts by divisions, repeat the parent and breadcrumb on each continuation page, and include a structured reporting-line table. Do not require hover for names or titles; verify grayscale readability.

For all report formats, use a static layout from the same authorized data model. Remove interactive-only affordances and animations. Apply the project's print/export and accessibility requirements; include a meaningful caption, structured text equivalent for complex diagrams, and explicit scope. Verify the actual generated output, not just the browser preview. Do not claim PDF tagging or accessibility compliance without testing.

## Suggested CSS implementation

**Timing and defaults:** Static by default; optional 180ms fade. Suggested card width 180px, minimum height 72px, row gap 48px, sibling gap 20px, corner radius 8px, link stroke 1.5px. Values are configurable design defaults, not reference measurements.

**Integration:** For a small known two-tier chart, use nested lists with flex children and a common horizontal bus; a single-child group needs no bus. The example assumes equal-width cards, at least two children for the bus selector, a 48px level gap, and no wrapping. For arbitrary depth, compute subtree bounds and render SVG connectors as in a node-link layout without requiring that skill to be installed.

```css
.ui-org-level {
  --org-gap: 48px;
  --org-sibling-gap: 20px;
  --org-line: #64748b;
  display: flex;
  justify-content: center;
  gap: var(--org-sibling-gap);
  list-style: none;
  margin: 0;
  padding: 0;
}
.ui-org-branch {
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
}
.ui-org-card {
  inline-size: var(--org-card-width, 180px);
  min-block-size: var(--org-card-height, 72px);
  box-sizing: border-box;
  padding: 10px;
  border: 1px solid var(--org-line);
  border-radius: var(--org-radius, 8px);
}
.ui-org-branch > .ui-org-level {
  position: relative;
  padding-block-start: var(--org-gap);
}
.ui-org-branch > .ui-org-level::before {
  content: "";
  position: absolute;
  inset-inline-start: 50%;
  inset-block-start: 0;
  block-size: calc(var(--org-gap) / 2);
  border-inline-start: 1.5px solid var(--org-line);
}
.ui-org-branch > .ui-org-level > .ui-org-branch::before {
  content: "";
  position: absolute;
  inset-inline-start: 50%;
  inset-block-start: calc(-1 * var(--org-gap) / 2);
  block-size: calc(var(--org-gap) / 2);
  border-inline-start: 1.5px solid var(--org-line);
}
.ui-org-branch > .ui-org-level:has(> :nth-child(2))::after {
  content: "";
  position: absolute;
  inset-inline: calc(var(--org-card-width, 180px) / 2);
  inset-block-start: calc(var(--org-gap) / 2);
  border-block-start: 1.5px solid var(--org-line);
}
@media print {
  .ui-org-card { break-inside: avoid; }
}
```

## Verification

Check reporting accuracy, one-child and multi-child branches, unequal subtrees, vacancies, dotted-line legend, permissions, readable labels, navigation, print continuation and grayscale. Verify flex bus only on supported equal-width simple tiers; otherwise use explicit SVG geometry. Record actual checks and unresolved limitations. Verify that static output contains the intended final data and no hidden entry-animation state.

## References

- [D3 hierarchy layouts](https://d3js.org/d3-hierarchy)
- [W3C: Complex images](https://www.w3.org/WAI/tutorials/images/complex/)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
