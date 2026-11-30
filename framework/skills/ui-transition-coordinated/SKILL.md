---
name: ui-transition-coordinated
description: Coordinate related interface transitions without delaying changes to application state. Use only for an approved interface scope.
---

# Transition Coordinated

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The sidebar width, selection shape, labels, and contextual rail change together in the recording. Exact durations and easing are not known.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Identify the state change and the participating visual elements. Keep one authoritative state and define start and end styles for each element.
2. Use shared project duration and easing tokens. Prefer native CSS transitions for simple changes; use approved tools only when necessary.
3. Commit semantic state and functional changes immediately. Use animation only to communicate the change. Avoid timer-based activation and avoid sequencing unrelated effects.
4. Prefer opacity and transform where appropriate; use a bounded layout transition only when needed. Interrupt or retarget transitions when the user changes state again.
5. Provide an immediate final state with prefers-reduced-motion. Avoid flashing, repeated decorative movement, and unnecessary motion.
6. Test actual responsiveness with the target project's approved tools before accepting the interaction.

## Verification

Test rapid reversal, resize, keyboard and touch input, reduced motion, and final state consistency. Check that animation does not delay user actions or cause unintended layout changes.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 240 ms layout, 160 ms entry, 120 ms exit; standard, decelerate, and accelerate curves.

**Integration:** Apply one shared state to the participating components. The token values coordinate their timelines without a JavaScript scheduler.

```css
.ui-coordinated-panel {
  --ui-panel-closed: 4rem;
  --ui-panel-open: 16rem;
  inline-size: var(--ui-panel-closed);
  transition: inline-size var(--ui-motion-layout, 240ms)
    var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1));
}
.ui-coordinated-panel[data-expanded="true"] {
  inline-size: var(--ui-panel-open);
}
.ui-coordinated-label {
  opacity: 0;
  transition: opacity var(--ui-motion-exit, 120ms)
    var(--ui-ease-in, cubic-bezier(.4, 0, 1, 1));
}
.ui-coordinated-panel[data-expanded="true"] .ui-coordinated-label {
  opacity: 1;
  transition: opacity var(--ui-motion-enter, 160ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1));
}
@media (prefers-reduced-motion: reduce) {
  .ui-coordinated-panel, .ui-coordinated-label,
  .ui-coordinated-panel[data-expanded="true"] .ui-coordinated-label { transition: none; }
}
```

These selectors illustrate coordination, not a requirement to use other optional skills. Apply the label effect to decorative or otherwise correctly managed content.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)

The optional [shared motion token example](references/motion-tokens.css) groups the common defaults. Merge selected tokens into the project token system rather than adding another design system. All other skills retain their own fallback values and do not require this reference file.
