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
