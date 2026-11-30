---
name: ui-progress-step-indicator
description: Show completed, current and pending workflow steps as connected labeled markers. Use only for an approved interface scope.
---

# Progress Step Indicator

## Scope and design intent

Communicate position in an ordered multi-step process rather than inventing a percentage or status based on visual position.

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not automatically activate related skills or introduce dependencies. Prefer native CSS and SVG for visual effects and reuse existing project tokens.

## Reference observation

The last video shows compact connected circular step markers in onboarding cards. Their exact visual state mapping and interactivity cannot be determined.

## Procedure

1. Derive ordered steps and their completed, current, pending, blocked or skipped states from actual workflow data. Use a labeled ordered list; mark the current step with aria-current="step" when appropriate.
2. Provide visible text or another accessible equivalent for step names and states. Use checkmarks, numbers, outlines or other non-color cues. Do not turn display-only markers into controls; provide links or buttons only for steps the user can actually access.
3. Connect adjacent markers using decorative lines. Keep each marker aligned to its step and each line tied to the relationship between adjacent steps, not merely the current index. Use a neutral connector for an incomplete relationship.
4. Use shared dimensions and semantic tokens. Support compact and expanded presentations, vertical alternative for narrow screens, and long labels.
5. Update semantic state immediately. Optionally transition marker colors or connector fill locally; do not show intermediate states as actual completion. Reduced motion shows final state instantly.

## Suggested CSS implementation

These values are configurable design defaults, not exact measurements from the reference.

**Timing and defaults:** 160 ms state transition, standard easing; suggested 24px marker, 2px connector, 8px label gap.

**Integration:** Example ordered list .ui-steps with direct li.ui-step children. Each contains .ui-step-marker and a real label below. Use data-state on the li and data-link-complete on the preceding step only when its connection to the next is complete. Mark the decorative marker hidden from assistive technology if text conveys the full state.

```css
.ui-steps {
  display: flex;
  list-style: none;
  margin: 0;
  padding: 0;
  --ui-step-size: 24px;
  --ui-step-line: 2px;
  --ui-step-neutral: #64748b;
  --ui-step-done: #166534;
}
.ui-step {
  position: relative;
  flex: 1;
  min-inline-size: 0;
  text-align: center;
}
.ui-step:not(:last-child)::after {
  content: "";
  position: absolute;
  inset-inline-start: 50%;
  inline-size: 100%;
  inset-block-start: calc((var(--ui-step-size) - var(--ui-step-line)) / 2);
  block-size: var(--ui-step-line);
  background: var(--ui-step-neutral);
  pointer-events: none;
}
.ui-step[data-link-complete="true"]::after {
  background: var(--ui-step-done);
}
.ui-step-marker {
  position: relative;
  z-index: 1;
  display: inline-grid;
  place-items: center;
  box-sizing: border-box;
  inline-size: var(--ui-step-size);
  block-size: var(--ui-step-size);
  border: 2px solid var(--ui-step-neutral);
  border-radius: 50%;
  background: var(--ui-step-surface, #fff);
  color: var(--ui-step-text, #111827);
  transition: border-color var(--ui-motion-enter, 160ms)
    var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1));
}
.ui-step[data-state="complete"] .ui-step-marker {
  border-color: var(--ui-step-done);
}
.ui-step[aria-current="step"] .ui-step-marker {
  outline: 2px solid var(--ui-step-current, #2563eb);
  outline-offset: 2px;
}
@media (prefers-reduced-motion: reduce) {
  .ui-step-marker { transition: none; }
}
```

The example uses equal-width horizontal steps. Use a vertical layout or approved compact text alternative if there is insufficient width; ensure list semantics are preserved when removing list styling. Keep current and completed state distinguishable without color.

## Verification

Test zero, one and many steps, completed/current/pending/skipped states, state changes, long labels, narrow layout, RTL, forced colors, contrast, keyboard actions if present, and reduced motion. Record observed results through the approved project verification process.

## References

- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
