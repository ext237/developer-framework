---
name: ui-transition-page-content
description: Transition page content while retaining the surrounding application shell. Use only for an approved interface scope.
---

# Transition Page Content

## Scope

Use this optional skill only for a component selected by the project owner. Follow installed accessibility, coding, and design standards. Do not activate related skills or introduce dependencies automatically.

## Reference observation

The third recording shows Moderation, Announcements, and a dashboard replacing one another while the navigation and header remain visible. Incoming content becomes visible progressively. Exact timing and source implementation are not established.

## Procedure

Keep the navigation and header outside the animated content region. Render the new route and its semantic state immediately. Prefer a short entry transition for the new content; optionally use a scoped View Transition for outgoing and incoming content when the router and browser support it. Do not delay route changes, data loading, focus management, or interaction. On unsupported browsers or reduced motion, render the destination without motion.

## Verification

Switch routes repeatedly, including during data loading. Check back navigation, keyboard focus, scroll restoration, the stationary shell, and reduced motion. Record observed results through the approved verification process.

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 180 ms entry, 120 ms exit, decelerate/accelerate curves; 6px travel.

**Integration:** Add the entry class to newly mounted route content only. Keep the shell outside this container. For an optional outgoing transition, the router may use the native View Transition API with the fallback of an immediate route update.

```css
.ui-page-enter {
  animation: ui-page-in var(--ui-motion-page, 180ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)) backwards;
}
@keyframes ui-page-in {
  from { opacity: 0; translate: 0 var(--ui-page-travel, 6px); }
  to { opacity: 1; translate: 0 0; }
}
.ui-page-enter:focus-within { animation: none; }
@media (prefers-reduced-motion: reduce) {
  .ui-page-enter { animation: none; }
}
```

Optional same-document View Transition: feature-detect document.startViewTransition, scope snapshots to the route content with view-transition-name, disable the root snapshot for that opt-in transition, use 120 ms exit and 180 ms entry, and skip the API when reduced motion is requested. Do not combine snapshot and entry animations for the same change. The router owns focus and scroll behavior.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
