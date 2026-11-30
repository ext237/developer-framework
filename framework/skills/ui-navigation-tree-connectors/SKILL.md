---
name: ui-navigation-tree-connectors
description: Render decorative branch and trunk lines to make nested navigation and hierarchical lists visually understandable. Use only for an approved interface scope.
---

# Navigation Tree Connectors

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The recording shows a thin vertical guide and short branches leading to nested Clients and Projects destinations. The nested selection is highlighted independently. The visible lines suggest parent-child relationships; their exact dimensions and underlying implementation are not known.

## Procedure

1. Preserve semantic parent-child structure with nested native lists and labeled links or disclosure buttons. Connectors are decorative and must not replace labels, indentation, or accessible hierarchy. Use tree semantics only when an actual tree widget and its keyboard model are selected.
2. Give every nested list its own logical indentation. Draw a vertical trunk through siblings and an elbow from the trunk to each row. End the final sibling's trunk at its own row center. Keep deeper levels aligned with their immediate parent, and preserve continuity through non-final siblings that have expanded descendants.
3. Use CSS pseudo-elements on list items and immediate row wrappers. Keep decorations outside hit testing. Use CSS logical properties so the layout mirrors in right-to-left contexts. Do not add a separate DOM object or JavaScript line-drawing routine for each connector.
4. Choose muted colors, thickness, indentation, and branch length from project tokens. Keep connectors behind the row contents and separate from active selection and hover. Where connectors convey useful information, ensure adequate contrast.
5. Keep row heights consistent if using a fixed center offset. For variable-height rows, use a row-centered layout or grid that accounts for actual label height; do not assume every label remains on one line. Avoid drawing phantom lines into hidden groups.
6. Do not animate connectors independently by default. When a separately selected accordion expands, let the lines reveal with the region and follow actual layout. Preserve the final hierarchy when reduced motion is enabled.

## Suggested CSS implementation

These values are design starting points, not exact measurements. Reuse project tokens. CSS handles visual changes; application code handles real state, permissions, and focus where needed.

**Timing and defaults:** Static by default; optional parent disclosure supplies its own timing. Suggested indentation 14px; branch length 8px; stroke 1px; row height 32px.

**Integration:** The example uses a nested ul.ui-branch-list with direct li children, each beginning with .ui-branch-row (link or button wrapper), optionally followed by another nested list. It assumes fixed single-line rows of 32px, no inter-item gaps, and logical indentation. For wrapped labels, adapt the trunk geometry to the actual first-row center using grid or a row-centered segment. Keep sufficient space for focus outlines.

```css
.ui-branch-list {
  --ui-tree-indent: 14px;
  --ui-tree-branch: 8px;
  --ui-tree-stroke: 1px;
  --ui-tree-row-height: 32px;
  --ui-tree-line: rgb(128 128 128 / 55%);
  list-style: none;
  margin: 0;
  padding: 0;
  padding-inline-start: var(--ui-tree-indent);
}
.ui-branch-list > li { position: relative; }
.ui-branch-list > li::before {
  content: "";
  position: absolute;
  inset-inline-start: calc(-1 * var(--ui-tree-branch));
  inset-block: 0;
  border-inline-start: var(--ui-tree-stroke) solid var(--ui-tree-line);
  pointer-events: none;
}
.ui-branch-list > li:last-child::before {
  inset-block-end: auto;
  block-size: calc(var(--ui-tree-row-height) / 2);
}
.ui-branch-list > li > .ui-branch-row {
  position: relative;
  min-block-size: var(--ui-tree-row-height);
  display: flex;
  align-items: center;
}
.ui-branch-list > li > .ui-branch-row::before {
  content: "";
  position: absolute;
  inset-inline-start: calc(-1 * var(--ui-tree-branch));
  inset-block-start: 50%;
  inline-size: var(--ui-tree-branch);
  border-block-start: var(--ui-tree-stroke) solid var(--ui-tree-line);
  pointer-events: none;
}
@media (forced-colors: active) {
  .ui-branch-list { --ui-tree-line: CanvasText; }
}
```

Use project layout tokens instead of local defaults when available. Verify nested list semantics with the supported assistive technology; some browsers may need role="list" when list-style is none. Do not let decorative connectors obscure text, focus, selection, or notification badges.

## Verification

Verify first, middle and last siblings, expanded descendants, multiple depth levels, single-child groups, hidden groups, long labels, zoom, narrow layouts, right-to-left layout, high contrast, focus, and selection. Confirm lines end at the correct row, do not span unrelated groups, and do not intercept pointer events. Record observed results through the approved project verification process.

## References

- [W3C: Disclosure navigation example](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/)
- [MDN: forced-colors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/forced-colors)
