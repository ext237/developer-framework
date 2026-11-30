---
name: ui-disclosure-staggered-collection
description: Reveal a collection of cards, rows, or grid items in reading order. Use only for an approved interface scope.
---

# Disclosure Staggered Collection

## Scope

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not activate related skills or introduce dependencies automatically.

## Reference observation

The third recording shows moderation cards and announcement rows appearing progressively across the content area. Exact timing and source implementation are not established.

## Procedure

Use the collection's existing DOM order. Apply a short opacity and translation entry effect to each newly visible item. Set a stable index from the existing render loop. Cap cumulative delay; do not replay the entire collection when one item changes. Keep item dimensions and controls available. Reveal focused items immediately. Disable stagger and translation with reduced motion.

## Verification

Test short and long collections, incremental updates, rapid navigation, keyboard focus during entry, and reduced motion. Record observed results through the approved verification process.

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 180 ms entry, 35 ms per item, 240 ms maximum delay, 6px travel.

**Integration:** Set --ui-index from each newly inserted item's reading order. Add the entry class only for the selected batch, not on routine rerenders.

```css
.ui-collection-enter {
  animation: ui-item-in var(--ui-motion-page, 180ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1))
    min(calc(var(--ui-index, 0) * var(--ui-stagger-item, 35ms)),
        var(--ui-stagger-item-cap, 240ms)) backwards;
}
@keyframes ui-item-in {
  from { opacity: 0; translate: 0 var(--ui-item-travel, 6px); }
  to { opacity: 1; translate: 0 0; }
}
.ui-collection-enter:focus-within { animation: none; }
@media (prefers-reduced-motion: reduce) {
  .ui-collection-enter { animation: none; }
}
```

Maximum illustrative reveal time is 420 ms. For virtualized lists, animate only the approved newly introduced visible batch, not every scroll event.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)

## Reveal order and overlap

Choose the sequence for the component: top-to-bottom, bottom-to-top, left-to-right, or right-to-left. Default to the actual visual reading order. For a reverse sequence of N items, assign index N - 1 - originalIndex. For a grid, calculate indexes from the approved visual traversal; do not change the DOM or keyboard order merely for decoration. Keep sequence direction separate from entry travel direction. Use data attributes or component tokens to choose the travel axis and sign; default to 6px upward entrance from below.

With five items, a 35ms stagger and 180ms duration, start at 0, 35, 70, 105 and 140ms; finish at 180, 215, 250, 285 and 320ms. Each starts before the preceding animation finishes. Render all real data immediately. The cap prevents a long list from delaying interaction. No JavaScript timer chain is needed.

```css
.ui-collection-enter {
  --ui-item-x: 0px;
  --ui-item-y: var(--ui-item-travel, 6px);
}
.ui-collection-enter[data-travel="from-top"] {
  --ui-item-y: calc(-1 * var(--ui-item-travel, 6px));
}
.ui-collection-enter[data-travel="from-left"] {
  --ui-item-x: calc(-1 * var(--ui-item-travel, 6px));
  --ui-item-y: 0px;
}
.ui-collection-enter[data-travel="from-right"] {
  --ui-item-x: var(--ui-item-travel, 6px);
  --ui-item-y: 0px;
}
/* Replace the original keyframes when configurable travel is selected. */
@keyframes ui-item-in {
  from { opacity: 0; translate: var(--ui-item-x) var(--ui-item-y); }
  to { opacity: 1; translate: 0 0; }
}
```

Verify the selected sequence, overlapping start times, capped duration, unchanged focus order and reduced-motion behavior. For native table rows, select the independent table-specific skill if desired; do not apply both entry animations to the same elements.
