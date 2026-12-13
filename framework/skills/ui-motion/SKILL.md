---
name: ui-motion
description: Motion for interfaces - page and panel transitions, staggered entrances, hover feedback, moving selection indicators, and count-up numbers. Use when adding or reviewing animation, transitions, or hover effects.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# UI motion

**Goal:** motion shows what changed. It never delays, hides, or replaces the real state, and it stops when the user asks for reduced motion.

The `css` and `javascript` skills apply to each effect. For glass, glow, and other static looks, use the `ui-design` skill.
Class, token, and attribute names in this skill are examples. Use the project's recorded convention.
Before you build a behavior that repeats, read the project's pattern register, `docs/project/patterns.md`. The `docs-project` skill has the rules.

## Choose the pattern

| Need | Read |
| --- | --- |
| New page content, or several parts that change together | [references/transitions.md](references/transitions.md) |
| New items that appear in order: labels, cards, list items, table rows | [references/entrances.md](references/entrances.md) |
| Pointer feedback on one control or row | [references/hover.md](references/hover.md) |
| One shape that moves to the hovered, selected, or current item | [references/indicators.md](references/indicators.md) |
| A number that counts up to its value | [references/count-up.md](references/count-up.md) |

Copy [assets/motion-tokens-template.css](assets/motion-tokens-template.css) into the project's tokens, and change the values for the project.

## Rules

1. Change the real state at once. Animation only shows the change. Never use a timer to enable a control or to show data.
2. Use CSS transitions and animations. Use JavaScript only to set a state attribute, an index, or a measured size.
3. Animate `opacity`, `transform`, `translate`, and `scale`. Animate a size only for a sidebar or an accordion.
4. Name each property in `transition`. Do not use `transition: all`.
5. Take durations, curves, and stagger from the tokens. The tokens are 0 under reduced motion. For each value that is not a token, add a `prefers-reduced-motion` rule.
6. Under reduced motion, show the final state at once. Remove only the movement. Keep the content and its meaning.
7. Animate an entrance once, for new content only. Do not replay it on a sort, a filter, a data refresh, or a rerender.
8. Cap each stagger: `min(calc(var(--index) * var(--stagger-step)), var(--stagger-cap))`.
9. Stop an entrance when focus is in the element: `:focus-within { animation: none; }`.
10. Keep hit areas, focus outlines, and the reading order still. Give decorative layers `pointer-events: none` and no accessible role.
11. Keep hover, focus, and selection as three different visible states. Hover never selects or navigates.
12. Do not flash more than three times in one second. Do not loop a decorative animation.
13. Use one effect for each element. Do not put two entrances on the same element.

## Tests

1. Run the checks in the pattern's reference file.
2. Run the component test template in the `web-testing` skill, once with reduced motion and once without.
3. Change the state five times in two seconds, then reverse it. The final view must match the last action.
4. Move focus with the keyboard during an entrance. The focused item must show at once.
5. Record a trace in the browser's Performance panel. Layout in each frame is permitted only for size animations.
