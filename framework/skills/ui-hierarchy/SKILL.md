---
name: ui-hierarchy
description: Patterns to show parent-child data - tree tables, Miller columns, nested cards, node-link trees and dendrograms, radial trees, organization charts, and treemaps, on screen and in printed reports. Use when showing folders, categories, accounts, reporting lines, or other hierarchies.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill and of its asset files."
---

# UI hierarchy

**Goal:** the user sees the true parent-child structure and can reach each record with a keyboard and a screen reader. Printed reports show the full scope.

The `html`, `css`, and `javascript` skills apply. For motion, use the `ui-motion` skill.
Class and token names in this skill are examples. Use the project's recorded convention.

## Choose the pattern

| The user's main question | Pattern | Read |
| --- | --- | --- |
| Where is this record, and what are its details? Browse many levels in rows. | Tree table | [references/tree-table.md](references/tree-table.md) |
| What is in this branch? Go down one path and see the other choices at each level. | Miller columns | [references/miller-columns.md](references/miller-columns.md) |
| What does each group contain? Few levels, with detail on each item. | Nested cards | [references/nested-cards.md](references/nested-cards.md) |
| Which parent does each record belong to? See the shape of the tree. | Node-link tree, dendrogram, or radial tree | [references/node-link.md](references/node-link.md) |
| Who reports to whom? | Organization chart | [references/org-chart.md](references/org-chart.md) |
| Which parts are largest? Compare sizes in the hierarchy. | Treemap | [references/treemap.md](references/treemap.md) |

## Layout and zoom library

Use D3 for the drawn patterns: node-link trees, radial trees, organization charts, and treemaps.

1. Use `d3-hierarchy` for positions and `d3-zoom` for zoom and pan. Install only the D3 modules that you use, at a fixed version.
2. D3 has the ISC license. It permits use in products that you sell. Keep its license notice with the code you ship.
3. D3 computes positions only. The rules in this skill apply to the result: the accessible equivalent, the keyboard, and the zoom buttons.
4. Tree tables, Miller columns, and nested cards use HTML and CSS. They do not need D3.

For a printed or PDF report of any pattern, also read [references/reports.md](references/reports.md).
For a menu of links in groups, use the `ui-navigation` skill.

## Data rules

1. Each node has a stable ID, a parent ID, a label, and a sibling order. Sort siblings the same way each time.
2. Before you draw, check the data. It has one root or a named forest, no cycles, and no missing parents. Each node has one parent.
3. When a node has two parents, or links form a cycle, the data is a graph, not a tree. Use a graph or an entity-relationship diagram. Do not drop or copy links to make it fit.
4. Show only the records that the user has permission to see. Check access for each node, not only for its parent.
5. Show "Has children", "Loading", "No children", and "Could not load" as different states.
6. When a parent opens, keep the selected ID and the focus on the control that opened it.

## Always

Nothing overrides these rules.

1. Give each pattern an accessible equivalent, such as a tree table, a nested list, or an outline. It has the same records and actions.
2. When the equivalent is on the page, set `aria-hidden="true"` on the diagram. Each action in the diagram must also be in the equivalent.
3. Make selection, focus, and hover three different visible states. Do not show selection with color only.
4. Give zoom and pan controls as buttons. Do not make drag the only way to move.
    To move a node to another parent on the same screen, use the rules in the `ui-components` skill's `references/drag-and-drop.md`.
5. For a `treegrid`, start from the tested asset. Do not use the `tree` role unless you build its full keyboard model.

## Method

Use the choices in `docs/project/patterns.md`. A value in this skill is a default. Never change a project to agree with a default.

1. Keep the diagram at a readable size, and let it scroll. Do not shrink a large tree to fit the screen by default.
2. For a large tree, load children when a node opens, or let the user search. Do not draw all nodes at once.
3. Show new nodes at once. An optional fade uses the `ui-motion` tokens.

## Tests

1. Run the checks in the pattern's reference file.
2. Test with these trees: one node, deep, wide, uneven, and data with a cycle.
3. Compare the shown parents and children with the source data.
4. Use only a keyboard. Reach each record and each action.
5. With a screen reader, check the level, the expanded state, and the selection.
6. Run axe, and check at 320 CSS pixels and at 200% zoom.
