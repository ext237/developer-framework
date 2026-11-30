---
name: ui-navigation-expandable-sidebar
description: Design a compact icon navigation rail with an optional expanded sidebar. Use only for an approved interface scope.
---

# Navigation Expandable Sidebar

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The video shows an icon rail that expands into a labeled sidebar with a search field, project list, and account area.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Identify the navigation destinations and the current destination from application state.
2. Use a named button to expand or collapse the sidebar. Set its expanded state and associate it with the controlled region.
3. Keep destination links, order, accessible names, and focus stable in both modes. Retain visible focus and the current-page state.
4. Set compact and expanded sizes with project tokens. Use a bounded layout transition if motion is enabled; otherwise change the layout immediately.
5. On narrow screens, use an approved responsive alternative. Do not obscure focused content or force horizontal scrolling.
6. Keep the navigation operable during interruption and rapid toggles.

## Verification

Test expansion and collapse with pointer, keyboard, and touch; verify focus, current destination, narrow layout, rapid toggles, and reduced motion.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).
