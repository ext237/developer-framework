---
name: ui-hover-highlight-bar
description: Add an optional full-row or horizontal pill highlight to interactive rows or navigation items. Use only for an approved interface scope.
---

# Hover Highlight Bar

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The expanded sidebar shows rounded horizontal row backgrounds with a lighter pointer highlight on a navigation row.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Use a stable row hit area and a decorative background behind the row contents.
2. Use project color and radius tokens. Keep the hover highlight visually different from the selected row.
3. Apply hover only for hover-capable input. Preserve a separate visible keyboard focus indicator and sufficient contrast.
4. Keep the text, icons, neighboring rows, and click targets fixed. Do not trigger selection or navigation from hover.
5. Change the background immediately when reduced motion is requested.

## Verification

Test pointer movement across row contents, focus, current and disabled rows, touch, and contrast; verify no layout change.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 120 ms, standard curve; radius 6px.

**Integration:** Use a full-row link or button. The row background must be independent of its selected style; use a distinct combined state if hover and selection overlap.

```css
.ui-highlight-row {
  border-radius: var(--ui-row-radius, 6px);
  transition: background-color var(--ui-motion-fast, 120ms)
    var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1));
}
@media (hover: hover) {
  .ui-highlight-row:not(:disabled):not([aria-disabled="true"]):hover {
    background-color: var(--ui-hover-bg, rgb(128 128 128 / 18%));
  }
  .ui-highlight-row[aria-current="page"]:hover {
    background-color: var(--ui-selected-hover-bg, rgb(128 128 128 / 30%));
  }
}
@media (prefers-reduced-motion: reduce) {
  .ui-highlight-row { transition: none; }
}
```

Do not combine with a sliding hover indicator unless explicitly selected.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
