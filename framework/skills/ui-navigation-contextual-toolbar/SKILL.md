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

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 160 ms entry, decelerate curve; optional 4px travel.

**Integration:** Render the authorized controls for the current route. Add the entry class only to newly mounted actions; keep shared actions stable. The default state is fully visible.

```css
.ui-toolbar-enter {
  animation: ui-toolbar-in var(--ui-motion-enter, 160ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)) backwards;
}
@keyframes ui-toolbar-in {
  from { opacity: 0; translate: 0 var(--ui-toolbar-travel, 4px); }
  to { opacity: 1; translate: 0 0; }
}
@media (prefers-reduced-motion: reduce) {
  .ui-toolbar-enter { animation: none; }
}
```

Render the actual action set immediately. Do not use setTimeout to make actions available.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
