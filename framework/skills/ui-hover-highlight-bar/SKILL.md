---
name: ui-hover-highlight-bar
description: Add an optional full-row or horizontal pill highlight to interactive rows or navigation items. Use only for an approved interface scope.
---

# Hover Highlight Bar

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The expanded sidebar shows rounded horizontal row backgrounds with a lighter pointer highlight on a navigation row.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Use a stable row hit area and a decorative background behind the row contents.
2. Use project color and radius tokens. Keep the hover highlight visually different from the selected row.
3. Apply hover only for hover-capable input. Preserve a separate visible keyboard focus indicator and sufficient contrast.
4. Keep the text, icons, neighboring rows, and click targets fixed. Do not trigger selection or navigation from hover.
5. Change the background immediately when reduced motion is requested.

## Verification

Test pointer movement across row contents, focus, current and disabled rows, touch, and contrast; verify no layout change.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).
