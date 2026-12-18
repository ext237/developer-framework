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

## Choose the pattern

| Need | Read |
| --- | --- |
| New page content, or several parts that change together | [references/transitions.md](references/transitions.md) |
| New items that appear in order: labels, cards, list items, table rows | [references/entrances.md](references/entrances.md) |
| Pointer feedback on one control or row | [references/hover.md](references/hover.md) |
| One shape that moves to the hovered, selected, or current item | [references/indicators.md](references/indicators.md) |
| A small movement past the final position, then back to it | [references/overshoot.md](references/overshoot.md) |
| A number that counts up to its value | [references/count-up.md](references/count-up.md) |

Copy [assets/motion-tokens-template.css](assets/motion-tokens-template.css) into the project's tokens, and change the values for the project.

## Always

Nothing overrides these rules.

1. Change the real state at once. Animation only shows the change. Never use a timer to enable a control or to show data.
2. Under reduced motion, show the final state at once. Remove only the movement. Keep the content and its meaning.
3. Stop an entrance when focus is in the element: `:focus-within { animation: none; }`.
4. Keep hit areas, focus outlines, and the reading order still. Give decorative layers `pointer-events: none` and no accessible role.
5. Keep hover, focus, and selection as three different visible states. Hover never selects or navigates.
6. Do not flash more than three times in one second. Do not loop a decorative animation.

## Method

Use the choices in `docs/project/patterns.md`. A value in this skill is a default. Never change a project to agree with a default.

1. Use the project's **Method for motion**. The default is CSS transitions and animations, with JavaScript only to set a state attribute, an index, or a measured size. An animation library of the project must obey reduced motion.
2. Animate `opacity`, `transform`, `translate`, and `scale`. Animate a size only for a sidebar or an accordion.
3. Name each property in `transition`. Do not use `transition: all`.
4. Take durations, curves, and stagger from the tokens. The tokens are 0 under reduced motion. For each value that is not a token, add a `prefers-reduced-motion` rule.
5. Animate an entrance once, for new content only. Do not replay it on a sort, a filter, a data refresh, or a rerender.
6. Cap each stagger: `min(calc(var(--index) * var(--stagger-step)), var(--stagger-cap))`.
7. Use one effect for each element. Do not put two entrances on the same element.
8. Consider an overshoot when a small movement makes a change of state easier to see. Use the standard curve for other movement. Read [references/overshoot.md](references/overshoot.md) before you use an overshoot.

## Tests

1. Run the checks in the pattern's reference file.
2. Run the component test template in the `web-testing` skill, once with reduced motion and once without.
3. Change the state five times in two seconds, then reverse it. The final view must match the last action.
4. Move focus with the keyboard during an entrance. The focused item must show at once.
5. Record a trace in the browser's Performance panel. Layout in each frame is permitted only for size animations.
