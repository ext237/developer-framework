---
name: ui-design
description: Visual design rules for application screens - visual hierarchy and attention, color roles with light and dark themes, spacing and proportion, grids, app typography, form layout, elevation and shadows, glass or glowing surfaces, and the native equivalents for Apple, Windows, and Android apps. Use when designing or reviewing how a screen, a panel, or a form looks, before or while writing its CSS.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# UI design

**Goal:** each screen shows the most important thing first and matches the other screens. It stays readable for each user, theme, and size.

This skill gives design decisions. The `css` skill gives the code standards and the tokens.
For movement, use the `ui-motion` skill. For a ready-made widget, use the `ui-components` skill.
Class and token names in this skill are examples. Use the project's recorded convention.

## Choose the topic

| Question | Read |
| --- | --- |
| What does the user see first? Which color, size, or position shows importance? | [references/attention.md](references/attention.md) |
| Which colors do text, surfaces, actions, and status use? How do light and dark themes work? | [references/color-themes.md](references/color-themes.md) |
| How much space goes where? Which grid, which proportions, which text sizes for an app? | [references/composition.md](references/composition.md) |
| How are labels, fields, groups, errors, and buttons arranged in a form? | [references/forms.md](references/forms.md) |
| Which panels sit above others, and how do shadows show it? | [references/elevation.md](references/elevation.md) |
| A translucent glass panel or a glowing edge | [references/surfaces.md](references/surfaces.md) |
| A native app: SwiftUI, AppKit, WinUI, Compose, or Electron | [references/platforms.md](references/platforms.md) |
| The screen looks generic, or each effect needs a reason | [references/smells.md](references/smells.md) |
| Before a merge, when `AGENTS.md` has a **Generic UI detector** line | [references/detector.md](references/detector.md) |

Start from the color, elevation, and layer tokens in the `css` skill's `assets/tokens-template.css`.

## Always

Nothing overrides these rules.

1. Meet WCAG 2.2 AA contrast in each theme. Text needs 4.5:1. Large text, icons, control edges, and focus outlines need 3:1.
   Never use color as the only signal.
2. Respect the user's settings: theme, contrast, reduced transparency, reduced motion, forced colors, and text size.
3. Make each target 24 by 24 CSS pixels or more. WCAG 2.2 success criterion 2.5.8 has the exceptions. Examples: a link inside text, or a smaller target with enough space around it.
4. Give each swipe, tilt, shake, pinch, or multi-finger action a normal control that does the same thing. Let the user turn off an action that starts from device motion. WCAG 2.2 success criteria 2.5.1 and 2.5.4.
5. Use one control type for each type of input in the app. Use one style for one meaning: one error style, one card style, one link style.
6. Give feedback for each user action at once. The control shows its pressed or busy state before the result arrives.
    Then show the result, or the progress of a long action. Announce the result to screen readers.
7. Read the project's pattern register, `docs/project/patterns.md`, before you write interface code. Use its design choices, and its entry for each feedback, notification, and interaction that occurs more than one time.
    The `docs-project` skill's [patterns reference](../docs-project/references/patterns.md) gives the rules.
8. When a design rule conflicts with an accessibility rule, the accessibility rule wins.

## Method

Use the choices in `docs/project/patterns.md`. A value in this skill is a default. Never change a project to agree with a default.

1. Give each screen one primary action. Make it the strongest element in its area. Make the other actions secondary or quiet.
2. Show importance with size, weight, position, and space first. Use color last.
3. Use the accent color for actions and the current selection only. Use status colors only for their meaning.
4. Take each color, space, radius, and shadow from a token. Do not add a value that is near a token value.
5. Design each screen in each theme of the project. The default is a light and a dark theme. When the **Dark theme** choice is "No", do not add a dark theme, and do not report it as missing.
6. Group related items with less space between them than between groups.
7. Align items to a shared edge. Each new edge adds visual noise.
8. Use decoration, such as glass, glow, and gradients, only when the project's choice permits it. Use it on a few surfaces only. Content stays on solid surfaces.
9. Give each effect a job: it tells the user what is happening, where they are, or what they can do. Remove an effect with no job. The patterns to avoid are in [references/smells.md](references/smells.md).
10. Write the interface text for the user. Do not show library names, internal state names, or IDs without a user reason.

## Permission states

1. Follow the approved UX for each protected control. Hide or disable the control as the feature requirement specifies.
2. When the user needs the reason or the next step, show accessible text near the control. Do not rely on gray styling or a hover tooltip.
3. Enforce access at the protected operation. The UI state does not enforce permission.

## Tests

1. Squint test: blur the screen, or step back. The primary action and the main content still stand out.
2. Grayscale test: turn off color. Each state, status, and selection is still clear.
3. Run axe in each theme of the project.
4. Check with `prefers-contrast: more` and with forced colors. Each control has a visible edge.
5. Check at 320 CSS pixels, at 200% zoom, and with larger text. Nothing overlaps or gets cut off.
6. Compare the screen with one other screen in the product. The same parts look the same.
7. Run the checks in each reference file that the screen uses.
8. Run the checks in [references/smells.md](references/smells.md).
9. Select each control that changes data or state. A visible change shows at once, and a screen reader announces the result.
10. Compare the screen with `docs/project/patterns.md`. Each control, position, and size agrees with the design choices. Each feedback and notification uses the function or component that its entry names.
11. With allowed and denied accounts, check the control state and any explanation that the UX specifies.
12. No-shadow test: turn off all shadows. Each control still looks like a control, from its shape, edge, label, or position.
