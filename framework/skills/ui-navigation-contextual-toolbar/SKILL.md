---
name: ui-navigation-contextual-toolbar
description: Design a secondary action rail whose available controls depend on the selected navigation destination. Use only for an approved interface scope.
---

# Navigation Contextual Toolbar

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The expanded navigation has a white vertical action rail; its icons and bottom label change when Home, Measure, or Reduce is selected.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Map each destination to its approved secondary actions, labels, and permissions.
2. Render actions from the actual current destination, not from hover state. Use named buttons or links according to their function.
3. Keep shared controls and their order stable where possible. Remove unavailable controls from the focus order.
4. Preserve focus on the initiating control; if a focused secondary action disappears, move focus to a logical surviving control.
5. Use the project layout and optional transition skill for the action changes. Do not block new actions until motion ends.
6. Do not implement a connected selection shape unless that separate skill is selected.

## Verification

Switch between destinations, including rapid changes; verify correct actions, focus, keyboard order, permissions, and immediate behavior with reduced motion.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).
