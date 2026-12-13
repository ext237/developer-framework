---
name: ui-components
description: Ready-made, accessible interface components with HTML, CSS, JavaScript, and usage rules - notice boxes, status pills, badges, tooltips, tabs, step indicators, a table with a detail panel, a stage board, drag and drop to move or sort items, and a System, Light, and Dark theme switch. Use when adding or changing one of these components, or when a design needs a pattern that this skill lists.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill and of its asset files."
---

# UI components

**Goal:** each common interface pattern has one tested version, so each project starts from markup, styles, and behavior that already meet the accessibility rules.

Each component has a reference file with the rules, and an `assets/<component>/` folder with the files to copy.
The components use the `html`, `css`, and `javascript` skills. Those rules apply to each component.
For visual design, motion, navigation, charts, and hierarchies, use the `ui-design`, `ui-motion`, `ui-navigation`, `ui-charts`, and `ui-hierarchy` skills.
For toasts, page banners, and the notification bell, use the `ui-notifications` skill.
Before you copy a component, read the project's pattern register, `docs/project/patterns.md`. When the project already has an entry for the behavior, use that entry. The `docs-project` skill has the rules.

## Components

| Component | Use for | Read | Files |
| --- | --- | --- | --- |
| Notice box | Info, success, warning, and error messages about the current task, and activity logs | [references/notice.md](references/notice.md) | [assets/notice/](assets/notice/) |
| Status pill | A record's status as a short label, such as "Overdue" | [references/status-pill.md](references/status-pill.md) | [assets/status-pill/](assets/status-pill/) |
| Badge | A dot or count for new items on one control | [references/badge.md](references/badge.md) | None |
| Tooltip | The name of an icon-only control, or a short description | [references/tooltip.md](references/tooltip.md) | [assets/tooltip/](assets/tooltip/) |
| Tabs | Panels on one page that the user switches between | [references/tabs.md](references/tabs.md) | [assets/tabs/](assets/tabs/) |
| Step indicator | The steps of a process, and which step is current | [references/steps.md](references/steps.md) | [assets/steps/](assets/steps/) |
| Table with detail panel | A table where the selected row shows its details beside it | [references/detail-preview.md](references/detail-preview.md) | None |
| Stage board | Records in columns, one column for each stage of a process | [references/stage-board.md](references/stage-board.md) | None |
| Drag and drop | Moving an item to another place on the same screen, or sorting a list | [references/drag-and-drop.md](references/drag-and-drop.md) | None |
| Theme switch | The user's choice of System, Light, or Dark theme | [references/theme-switch.md](references/theme-switch.md) | [assets/theme-switch/](assets/theme-switch/) |

## Rules

1. Use a component only when the design calls for it. Do not add components the task did not ask for.
2. Copy the files into the project. Change the values through the component's custom properties, not by editing each rule.
3. The components use the tokens from the `css` skill's tokens template, with no fallback values. Copy the tokens first. Add each token that a component uses and the project does not have. Check the contrast of each new color pair in both themes.
4. The class names are examples. Rename them to the project's convention when it differs. Change the CSS, HTML, scripts, and tests together.
5. Keep the accessibility parts: headings, names, roles, focus behavior, and the 2.75rem targets.
6. Test each component with the checks in its reference file and with the component test template in the `web-testing` skill.

## Add a component

1. Write `references/<component>.md`: when to use it, its variants, its markup rules, and its tests.
2. Put the HTML, CSS, and JavaScript in `assets/<component>/`.
3. Run html-validate, Stylelint, ESLint, and Prettier on the files.
4. Add a row to the table above.
