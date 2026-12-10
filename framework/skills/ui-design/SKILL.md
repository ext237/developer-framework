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

## Rules

1. Give each screen one primary action. Make it the strongest element in its area. Make the other actions secondary or quiet.
2. Show importance with size, weight, position, and space first. Use color last, and never as the only signal.
3. Use the accent color for actions and the current selection only. Use status colors only for their meaning.
4. Take each color, space, radius, and shadow from a token. Do not add a value that is near a token value.
5. Design each screen in the light and the dark theme. Neither theme is an afterthought.
6. Meet WCAG 2.2 AA contrast in each theme. Text needs 4.5:1. Large text, icons, control edges, and focus outlines need 3:1.
7. Group related items with less space between them than between groups.
8. Align items to a shared edge. Each new edge adds visual noise.
9. Keep one visual style for one meaning across the product: one error style, one card style, one link style.
10. Respect the user's settings: theme, contrast, reduced transparency, reduced motion, forced colors, and text size.
11. Use decoration, such as glass, glow, and gradients, on a few surfaces only. Content stays on solid surfaces.
12. When a design rule conflicts with an accessibility rule, the accessibility rule wins.
13. Give each effect a job: it tells the user what is happening, where they are, or what they can do. Remove an effect with no job. The patterns to avoid are in [references/smells.md](references/smells.md).
14. Write the interface text for the user. Do not show library names, internal state names, or IDs without a user reason.
15. Give feedback for each user action at once. The control shows its pressed or busy state before the result arrives.
    Then show the result, or the progress of a long action. Announce the result to screen readers.
16. Use the project's pattern register, `docs/project/patterns.md`, for each feedback, notification, and interaction that occurs more than one time.
    The `docs-project` skill's [patterns reference](../docs-project/references/patterns.md) gives the rules.

## Tests

1. Squint test: blur the screen, or step back. The primary action and the main content still stand out.
2. Grayscale test: turn off color. Each state, status, and selection is still clear.
3. Run axe in the light theme and in the dark theme.
4. Check with `prefers-contrast: more` and with forced colors. Each control has a visible edge.
5. Check at 320 CSS pixels, at 200% zoom, and with larger text. Nothing overlaps or gets cut off.
6. Compare the screen with one other screen in the product. The same parts look the same.
7. Run the checks in each reference file that the screen uses.
8. Run the checks in [references/smells.md](references/smells.md).
9. Select each control that changes data or state. A visible change shows at once, and a screen reader announces the result.
10. Compare each feedback and notification with `docs/project/patterns.md`. Each one uses the function or component that its entry names.
