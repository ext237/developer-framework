---
name: ui-tooltip-contextual-reveal
description: Reveal a short contextual tooltip beside an interactive control on hover or keyboard focus, especially in collapsed navigation and toolbars. Use only for an approved interface scope.
---

# Contextual tooltip reveal

## Scope

Use this optional skill for selected navigation, toolbars, buttons, chart controls, or other applicable components. Follow the installed accessibility and coding standards. Do not activate another design skill or add a dependency automatically.

## Procedure

1. For a collapsed toolbar, sidebar, or navigation rail, show the label of each icon-only control in a tooltip when the pointer hovers over that control. Place the tooltip immediately outside the rail, beside the hovered icon, on the side facing the available content area. Align the tooltip with the center of the icon. For a horizontal toolbar, prefer the side with available space above or below the control.
2. Anchor the tooltip to the control, not the pointer. Flip or shift its position to fit the viewport; avoid clipping by a scroll container or overlay. Use an approved positioning primitive when necessary. Keep the rail and surrounding layout stationary.
3. Show the same tooltip immediately on keyboard focus. Give each control a persistent accessible name independent of the tooltip. Use role="tooltip" and associate descriptive text with the trigger through aria-describedby where applicable. Avoid announcing the same label twice. Keep focus on the trigger; never place interactive elements inside the tooltip.
4. Hide a label-only tooltip when the toolbar expands and displays the same label. Retain a tooltip for additional useful information only when separately approved. Dismiss an open tooltip on expansion, activation, or removal of its trigger.
5. Use a short initial hover delay. During movement between controls in the same toolbar, allow subsequent tooltips to appear without the initial delay for a brief warm period. Show only one tooltip per toolbar at a time. Do not open a tooltip from emulated touch hover.
6. Keep the tooltip visible while the pointer remains over the trigger or tooltip, or keyboard focus remains on the trigger, unless the user dismisses it or its information becomes invalid. Allow Escape to dismiss it without moving focus or the pointer. Do not reopen it until a new hover or focus interaction. Provide a hoverable path across any gap. Do not use a fixed automatic dismissal timer.
7. On touch devices, keep controls understandable without tooltips. Provide an explicit way to expand the toolbar or display labels. Do not intercept the normal activation gesture merely to show a tooltip.
8. Use the installed accessible tooltip primitive when it satisfies these requirements. Prefer CSS for the visual transition. Application state may handle hover delays, dismissal, and collision-aware positioning where CSS alone is insufficient. A native title attribute or a CSS-only :hover rule is not an adequate replacement for the required behavior.

## Suggested CSS implementation

These values are starting points, not measurements from the video. Reuse approved project tokens.

**Timing and defaults:** 300 ms initial hover delay, 0 ms keyboard-focus or warm hover delay, 500 ms warm period after dismissal by pointer exit, 120 ms entry, 100 ms exit, 8 px offset, 4 px entry travel, 6 px radius. Use a decelerating entry curve and an accelerating exit curve. Do not use motion to delay interaction.

**Integration:** Use the approved overlay primitive to manage the accessible open state, keyboard events, pointer persistence, and positioning. Pass the hover timing and offset tokens to that primitive through its configuration. The CSS below styles an already positioned tooltip surface. The primitive sets data-placement to the actual physical side after collision handling and exposes entry/exit state while the element is mounted. Do not animate the wrapper that the positioning engine uses for placement.

```css
:root {
  --ui-tooltip-hover-delay: 300ms;
  --ui-tooltip-warm-period: 500ms;
  --ui-tooltip-enter: 120ms;
  --ui-tooltip-exit: 100ms;
  --ui-tooltip-offset: 8px;
  --ui-tooltip-travel: 4px;
  --ui-tooltip-radius: 6px;
  --ui-tooltip-bg: #182433;
  --ui-tooltip-text: #fff;
}
.ui-tooltip-surface {
  --ui-tooltip-x: 0px;
  --ui-tooltip-y: 0px;
  max-inline-size: min(18rem, calc(100vw - 2rem));
  overflow-wrap: anywhere;
  padding: .375rem .625rem;
  border-radius: var(--ui-tooltip-radius, 6px);
  background: var(--ui-tooltip-bg, #182433);
  color: var(--ui-tooltip-text, #fff);
  font-size: .875rem;
  line-height: 1.4;
}
.ui-tooltip-surface[data-placement="right"] {
  --ui-tooltip-x: calc(-1 * var(--ui-tooltip-travel, 4px));
}
.ui-tooltip-surface[data-placement="left"] {
  --ui-tooltip-x: var(--ui-tooltip-travel, 4px);
}
.ui-tooltip-surface[data-placement="bottom"] {
  --ui-tooltip-y: calc(-1 * var(--ui-tooltip-travel, 4px));
}
.ui-tooltip-surface[data-placement="top"] {
  --ui-tooltip-y: var(--ui-tooltip-travel, 4px);
}
.ui-tooltip-surface[data-entering] {
  animation: ui-tooltip-in var(--ui-tooltip-enter, 120ms)
    var(--ui-ease-out, cubic-bezier(0, 0, .2, 1)) both;
}
.ui-tooltip-surface[data-exiting] {
  animation: ui-tooltip-out var(--ui-tooltip-exit, 100ms)
    var(--ui-ease-in, cubic-bezier(.4, 0, 1, 1)) both;
}
@keyframes ui-tooltip-in {
  from { opacity: 0; translate: var(--ui-tooltip-x) var(--ui-tooltip-y); }
  to { opacity: 1; translate: 0 0; }
}
@keyframes ui-tooltip-out {
  from { opacity: 1; }
  to { opacity: 0; }
}
@media (prefers-reduced-motion: reduce) {
  .ui-tooltip-surface[data-entering],
  .ui-tooltip-surface[data-exiting] { animation: none; }
}
@media (forced-colors: active) {
  .ui-tooltip-surface {
    color: CanvasText;
    background: Canvas;
    border: 1px solid CanvasText;
  }
}
```

The delay and offset tokens configure the overlay primitive; they do not require a second CSS delay. A React Aria project can use its existing TooltipTrigger and Tooltip components, with the selected delay, placement, and offset. Verify the primitive's actual dismissal and hover persistence behavior in the installed version. Adapt state attributes to the primitive's documented API. The hover warm period is a design target, not a requirement to override an existing accessible implementation. Reduced motion removes visual movement, not the tooltip or its accessible text.

## Verification

Test every icon-only control in collapsed vertical and horizontal toolbars. Verify adjacent placement, no layout shift, collision handling at viewport edges, rapid pointer movement, persistence while hovering the tooltip, Escape dismissal without immediate reopening, keyboard focus, touch operation, zoom, contrast, scrolling, right-to-left layout, expansion, and reduced motion. Check that controls retain their accessible names with the tooltip closed. Confirm the tooltip is absent for redundant visible labels in expanded mode. Record observed results through the approved project verification process.

## References

- [W3C: Content on Hover or Focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus)
- [W3C: Tooltip Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/)
- [React Aria: Tooltip](https://react-spectrum.adobe.com/react-aria/Tooltip.html)
