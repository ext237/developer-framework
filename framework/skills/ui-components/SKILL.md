---
name: ui-components
description: Ready-made, accessible interface components with HTML, CSS, JavaScript, and usage rules - such as notice boxes for info, success, warning, error, and activity logs. Use when adding or changing one of these components, or when a design needs a pattern that this skill lists.
---

# UI components

**Goal:** each common interface pattern has one tested version, so each project starts from markup, styles, and behavior that already meet the accessibility rules.

Each component has a reference file with the rules, and an `assets/<component>/` folder with the files to copy.
The components use the `html`, `css`, and `javascript` skills. Those rules apply to each component.

## Components

| Component | Use for | Read | Files |
| --- | --- | --- | --- |
| Notice box | Info, success, warning, and error messages about the current task, and activity logs | [references/notice.md](references/notice.md) | [assets/notice/](assets/notice/) |

## Rules

1. Use a component only when the design calls for it. Do not add components the task did not ask for.
2. Copy the files into the project. Change the values through the component's custom properties, not by editing each rule.
3. Map the component's colors to the project's tokens when the project has a palette. Check the contrast of each new color pair.
4. The class names are examples. Rename them to the project's convention when it differs. Change the CSS, HTML, scripts, and tests together.
5. Keep the accessibility parts: headings, names, roles, focus behavior, and the 2.75rem targets.
6. Test each component with the checks in its reference file and with the `web-testing` skill.

## Add a component

1. Write `references/<component>.md`: when to use it, its variants, its markup rules, and its tests.
2. Put the HTML, CSS, and JavaScript in `assets/<component>/`.
3. Run html-validate, Stylelint, ESLint, and Prettier on the files.
4. Add a row to the table above.
