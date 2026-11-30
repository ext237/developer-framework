---
name: ui-navigation-nested-accordion
description: Design nested navigation disclosure groups with optional accordion behavior and animated chevrons. Use only for an approved interface scope.
---

# Navigation Nested Accordion

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The recording shows expandable Clients and Projects groups. The visible sublists contain Directory, Leads, Contracts and Active, Archived, Templates respectively. Rows below a group change position as its sublist changes. A chevron indicates group state. The precise motion curve and whether only one group may be open at a time cannot be established from sampled frames.

## Procedure

1. Use a named navigation landmark with native nested lists. Use a native button for group disclosure and links for destinations. If a parent also has a destination, use a separate link and disclosure button rather than overloading one control.
2. Set aria-expanded on the disclosure button and associate it with the child region using aria-controls and a unique ID. Set aria-current="page" on the actual destination link, not merely the open group. Do not use ARIA tree or menu roles unless the project implements those interaction patterns.
3. Make disclosure independent of navigation and selection. Choose whether groups can open independently or behave as an exclusive accordion. For exclusive behavior, close the prior group on a deliberate activation; do not change the current route just because a group closes. Reveal the current destination's ancestor groups when appropriate.
4. Keep sublists in normal layout flow. Animate expansion of the child region from zero to its natural size, and rotate the chevron toward the expanded direction. Keep neighboring rows and their hit targets coherent as they move. Do not use a guessed max-height or JavaScript frame loop.
5. Keep application state authoritative. On collapse, if focus is inside the child region, return it to the controlling button before making the region inert. Set inert immediately on collapsed content, remove it when open, and ensure hidden controls are not keyboard or assistive technology targets. Do not use aria-hidden on a focused element. If inert is unsupported, use an immediate hidden/conditional-rendering fallback. Keep focus and state correct when an animation is interrupted.
6. Choose responsive behavior for a collapsed outer sidebar: expand it or provide an accessible disclosure alternative. Do not strand child destinations behind icon-only controls. Use connector and tooltip skills only when separately selected.
7. Under reduced motion, update region size and chevron orientation immediately. Preserve scroll position where practical.

## Suggested CSS implementation

These values are design starting points, not exact measurements. Reuse project tokens. CSS handles visual changes; application code handles real state, permissions, and focus where needed.

**Timing and defaults:** 220 ms group expansion/collapse; 160 ms chevron rotation; standard easing; 12px child indentation suggested. No delay before updating expanded state.

**Integration:** Use a group wrapper with a button followed by a controlled .ui-nested-region element whose direct .ui-nested-inner child contains the list. Bind data-expanded and inert to the actual disclosure state. The example assumes a right-facing chevron SVG with its own wrapper. Place group padding inside the inner content, not on the animated track. Use an immediate hidden fallback if smooth track interpolation is unavailable or the region cannot be safely clipped.

```css
.ui-nested-region {
  display: grid;
  grid-template-rows: 0fr;
  transition: grid-template-rows var(--ui-accordion-duration, 220ms)
    var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1));
}
.ui-nested-region[data-expanded="true"] {
  grid-template-rows: 1fr;
}
.ui-nested-inner {
  min-block-size: 0;
  overflow: hidden;
}
.ui-nested-region[data-expanded="true"] .ui-nested-inner {
  /* Leave enough inner padding for focus outlines. */
}
.ui-nested-list {
  padding-inline-start: var(--ui-nav-indent, 12px);
}
.ui-nested-chevron {
  display: inline-flex;
  transition: rotate var(--ui-chevron-duration, 160ms)
    var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1));
}
[aria-expanded="true"] .ui-nested-chevron { rotate: 90deg; }
.ui-nested-chevron:dir(rtl) { rotate: 180deg; }
[aria-expanded="true"] .ui-nested-chevron:dir(rtl) { rotate: 90deg; }
@media (prefers-reduced-motion: reduce) {
  .ui-nested-region, .ui-nested-chevron { transition: none; }
}
```

Test interpolation in the target browser; unsupported interpolation may snap to the correct final layout. Use a native details/summary disclosure if it meets the project's interaction requirements and omit the track animation if it cannot be implemented accessibly. If clipping would obscure focused controls, use the immediate disclosure alternative. Prefer a dedicated chevron SVG over animating text glyphs.

## Verification

Verify nested groups, both independent and exclusive behavior as selected, current-route ancestors, focus return on collapse, keyboard and touch activation, rapid reversals, multi-line labels, deep nesting, scrolling, right-to-left layout, reduced motion, and fallback behavior. Check that collapsed links are unavailable to focus and assistive technology and that opening a group does not activate a destination. Record observed results through the approved project verification process.

## References

- [W3C: Disclosure navigation example](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/)
- [W3C: Navigation with top-level links](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/)
- [MDN: grid-template-rows](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-rows)
