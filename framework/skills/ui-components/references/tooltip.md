# Tooltip

**Goal:** a short text label shows beside a control on hover and on keyboard focus. The control works without it.

Files: [../assets/tooltip/tooltip.css](../assets/tooltip/tooltip.css), [../assets/tooltip/tooltip.html](../assets/tooltip/tooltip.html), [../assets/tooltip/tooltip.js](../assets/tooltip/tooltip.js).

## When to use it

1. Use a tooltip to show the name of an icon-only control, or a short description.
2. Do not put links, buttons, or other controls in a tooltip. Use a popover or a dialog.
3. Do not put information that the user must have in a tooltip only. Touch users do not get it.
4. A `title` attribute is not a tooltip. Keyboard and touch users do not get it.

## Two types

| Type | Markup |
| --- | --- |
| Label: the tooltip repeats the control's name | `aria-label` on the control. The tooltip has `aria-hidden="true"`, so the name is read once. |
| Description: the tooltip adds information | The control has `aria-describedby` with the tooltip's `id`. |

## Behavior

1. Show after a 300ms hover. When another tooltip in the group closed less than 500ms ago, show at once.
2. Show at once on keyboard focus.
3. Keep it open while the pointer is on the control or on the tooltip, or while the control has focus.
4. Close it with Escape, without moving focus. Do not open it again until a new hover or focus.
5. Do not close it on a timer.
6. Show one tooltip at a time.
7. Do not show it on touch. Touch users get the label in another way, such as an open sidebar.
8. Place it beside the control, on the side with space. Flip it to the other side, or below, when it does not fit.
9. In an open sidebar, where the label is visible, do not show label tooltips. Add `data-tooltip-collapsed-only` to the control.

The asset uses the Popover API, so a scroll container does not cut off the tooltip.
The asset places the tooltip with CSS anchor positioning. In a browser without CSS anchor positioning, `tooltip.js` places the tooltip.
When the project has a tested tooltip component, such as from its framework, use it and check it against this list.

## Tests

1. Hover each control. The tooltip shows after the delay, beside the control.
2. Move from one control to the next. The second tooltip shows at once.
3. Tab to each control. The tooltip shows at once and closes on blur.
4. Press Escape. The tooltip closes, and focus stays on the control.
5. Move the pointer from the control onto the tooltip. It stays open.
6. Put a control at each screen edge. The tooltip flips and stays on screen.
7. Do test 6 in a browser with CSS anchor positioning and in a browser without it.
8. With a screen reader, the label is read once.
