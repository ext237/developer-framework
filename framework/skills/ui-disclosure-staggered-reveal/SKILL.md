---
name: ui-disclosure-staggered-reveal
description: Reveal optional text and details in a staggered sequence during an approved expansion or entry transition. Use only for an approved interface scope.
---

# Disclosure Staggered Reveal

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The second sidebar recording shows labels becoming sharp and opaque in sequence from the upper rows toward the lower rows while the icons stay visible. The sampled frames suggest a reveal of roughly half a second; exact per-row timing and blur are not known.

## Procedure

1. Identify the expansion state, visible icons, optional labels, and the order of the reveal. Keep accessible names and essential controls available in both states.
2. Apply the effect to label wrappers only. Keep icons, hit areas, and the surrounding row layout stable. Reserve enough space for labels as the sidebar expands.
3. Transition each label from transparent and optionally slightly blurred to opaque and sharp. Assign a zero-based sequence index in visual order. Use a delay equal to index multiplied by the stagger interval, capped to prevent long lists from creating long delays.
4. As suggested starting values, use a 160 ms label transition, a 30 ms stagger, a 300 ms maximum delay, and an optional 2 px initial blur. Store values in project tokens or component settings. These are tunable design defaults, not measurements.
5. On collapse or reversal, cancel pending reveals and apply the latest state. Do not delay availability of functional controls or hide a focused control without a logical focus destination. Make focused content immediately visible if it would otherwise be obscured by the effect.
6. For reduced motion, set all labels to their final visibility immediately without blur or stagger. Do not apply blur to essential reading content or use this skill to postpone actual loading.

## Verification

Expand and collapse repeatedly. Test short and long label sets, narrow and wide layouts, long text, zoom, keyboard navigation during the sequence, touch, and reduced motion. Confirm the order and maximum delay and verify that no hidden control is inadvertently focusable.
Record observed results through the approved project verification process.

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 160 ms entry, 30 ms per label, 300 ms maximum delay, 2px optional blur.

**Integration:** Set --ui-index to a nonnegative integer in reading order. Apply only to visible label wrappers when expansion starts; remove the state on collapse. Base content is visible when no entry state is active.

```css
.ui-label-reveal[data-entering="true"] {
  animation: ui-label-in var(--ui-motion-enter, 160ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1))
    min(calc(var(--ui-index, 0) * var(--ui-stagger-label, 30ms)),
        var(--ui-stagger-cap, 300ms)) backwards;
}
@keyframes ui-label-in {
  from { opacity: 0; filter: blur(var(--ui-label-blur, 2px)); }
  to { opacity: 1; filter: none; }
}
.ui-label-reveal[data-entering="true"]:focus-within,
:focus-visible .ui-label-reveal[data-entering="true"] { animation: none; }
@media (prefers-reduced-motion: reduce) {
  .ui-label-reveal[data-entering="true"] { animation: none; }
}
```

Maximum illustrative reveal time is 460 ms. Blur is optional; set its token to 0px if clarity or performance suffers.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)
