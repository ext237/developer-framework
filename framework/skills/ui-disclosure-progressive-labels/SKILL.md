---
name: ui-disclosure-progressive-labels
description: Reveal optional labels and secondary details as available interface space increases. Use only for an approved interface scope.
---

# Disclosure Progressive Labels

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The sidebar reveals workspace text, navigation labels, project names and counts, upgrade details, and account text as it expands.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Identify essential controls, accessible names, and optional visible details. Keep essential actions available in compact mode or through an explicit accessible alternative.
2. Use the approved expansion state as the single source of truth. Keep names available to assistive technology even when the visible labels are absent.
3. Remove hidden interactive content from the focus order. Do not hide a focused control without providing a logical focus destination.
4. Reveal text and optional details using a layout that prevents clipping or unreadable intermediate states. Use project transition tokens only if selected.
5. Keep labels and actions synchronized with the current state. Provide immediate disclosure without motion when requested.

## Verification

Test compact and expanded modes, keyboard traversal, accessible names, text zoom, long labels, touch, and rapid reversal.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 160 ms, decelerate curve; 4px optional travel.

**Integration:** Use this example for noninteractive label wrappers. Update data-expanded from state; retain each control's accessible name in compact mode.

```css
.ui-sidebar-label {
  opacity: 0;
  translate: var(--ui-label-travel, 4px) 0;
  visibility: hidden;
}
.ui-sidebar[data-expanded="true"] .ui-sidebar-label {
  opacity: 1;
  translate: 0 0;
  visibility: visible;
  transition: opacity var(--ui-motion-enter, 160ms)
      var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)),
    translate var(--ui-motion-enter, 160ms)
      var(--ui-ease-out, cubic-bezier(0, 0, .2, 1));
}
@media (prefers-reduced-motion: reduce) {
  .ui-sidebar-label { translate: none; }
  .ui-sidebar[data-expanded="true"] .ui-sidebar-label { transition: none; }
}
```

For interactive details, use native hidden/inert or conditional rendering as appropriate; never rely on a visual effect to manage focus.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
