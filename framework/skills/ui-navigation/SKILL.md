---
name: ui-navigation
description: Accessible navigation patterns - a sidebar that collapses to icons, nested menu groups with tree lines, and a toolbar whose actions change with the page. Use when building or reviewing site or application navigation, menus, sidebars, toolbars, or a Settings page.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill and of its asset files."
---

# UI navigation

**Goal:** users can see where they are, reach each destination with a keyboard, pointer, or touch, and the navigation stays usable at each screen width.

The `html`, `css`, and `javascript` skills apply. For motion, use the `ui-motion` skill.
Class and attribute names in this skill are examples. Use the project's recorded convention.

## Choose the pattern

| Need | Read | Files |
| --- | --- | --- |
| A side menu that collapses to icons, with labels, badges, and tooltips | [references/sidebar.md](references/sidebar.md) | [assets/sidebar/](assets/sidebar/) |
| Menu groups that open and close, with optional tree lines | [references/nested-menu.md](references/nested-menu.md) | [assets/sidebar/](assets/sidebar/) |
| A toolbar whose actions change with the current page | [references/toolbar.md](references/toolbar.md) | None |
| A Settings page: where to put it, how to group settings, controls, and saving | [references/settings-page.md](references/settings-page.md) | None |

Related patterns: tabs and tooltips are in the `ui-components` skill. Moving hover and selection shapes are in the `ui-motion` skill.

## Always

Nothing overrides these rules.

1. Use `<nav>` with an `aria-label` for each navigation region. Use lists of links for destinations.
2. Use `<a href>` for a destination and `<button>` for an action, such as opening a group. Do not make one control do both.
3. Set `aria-current="page"` on the link to the current page. Show the current page with more than color, such as a bar or bold text.
4. Do not use the ARIA `menu`, `menubar`, or `tree` roles for site navigation. They need a full keyboard model that site navigation does not use.
5. Set `aria-expanded` on each button that opens or closes something, and `aria-controls` with the `id` of what it controls.
6. Keep each control's accessible name when its visible label is hidden.
7. Remove hidden controls from the focus order with `hidden`, `inert`, or `display: none`. Before you hide a control that has focus, move focus to the button that hid it.
8. Keep the link order the same in each state and at each width.
9. Make each target 24 by 24 CSS pixels or more. The `ui-design` skill has the exceptions.
10. Hover never changes the current page or opens a group.
11. Do not make the page scroll sideways. Each destination stays reachable on a narrow screen.

## Method

Use the choices in `docs/project/patterns.md`. A value in this skill is a default. Never change a project to agree with a default.

1. Make each target the project's **Target size**. The default is 2.75rem (44px).
2. On a narrow screen, use the project's **Navigation on a narrow screen**. The default is one menu button. A tab bar is an option for three to five main sections.

## Tests

1. Run the checks in the pattern's reference file.
2. Run the component test template in the `web-testing` skill.
3. Use only a keyboard. Reach each destination, open and close each group, and see where focus goes.
4. With a screen reader, check the navigation name, the current page, and the expanded state of each button.
5. Check at 320 CSS pixels and at 200% zoom.
