# Overshoot

**Goal:** a short movement past the end position shows a change of state. The element then stops at its end position.

## Choose the effect

| Change | Effect to consider |
| --- | --- |
| Switch, check mark, or part of an icon | Small movement in the direction of the change |
| Selected tab or accordion arrow | Small overshoot when the element moves or turns |
| Menu, popover, or toast entrance | Small overshoot on movement or scale |
| Count badge that changes | Small increase in scale |
| Page, large panel, or exit | Standard curve, without overshoot |

1. Follow the project's motion choice in `docs/project/patterns.md`. Do not add an overshoot to each control.
2. Use an overshoot for feedback on a change of state, not for ordinary hover.
3. Keep the control and its hit area still. Move only the part that shows the change.
4. Use the standard curve for a large movement. Do not make page content or its layout bounce.

## CSS timing

The `linear` keyword gives a constant rate of change. The `linear()` function connects a series of points to make a timing curve.

- An output value of 0 is the start. A value of 1 is the end.
- An output above 1 moves past the end. An output below 0 moves past the start.
- A percentage after an output gives its time in the transition.
- The distance depends on the difference between the start and end values. A value of 1.1 on a 20px movement adds 2px.

Use `--ease-overshoot` for a small overshoot. Use `--ease-flick` only for a small shift between two near positions. The [motion tokens](../assets/motion-tokens-template.css) give example curves and a fallback.

1. Use `linear()` in a transition or an animation timing function. Do not add a library for this effect.
2. Keep the first output at 0 and the last output at 1.
3. Use an overshoot on translation, rotation, or scale. Use a standard curve for opacity.
4. Calculate the peak travel or rotation from the actual change in value. For scale, check the rendered size at its peak.
5. Do not let the effect cause scrollbars, clipped content, or overlap with other controls. If reversal can exceed the available space, use the standard curve.
6. Do not let an overshoot make a scale value negative.
7. Use the project's duration tokens. Under reduced motion, the duration must be 0.
8. Keep a standard timing curve for browsers without `linear()`. Use `@supports` to check the actual CSS timing property.
9. Do not wait for a transition event to set the real state.

## Example: direction on a sidebar button

The button has an accessible name and `aria-expanded` set from the sidebar state. The mark inside the button is decorative. Keep the button, the hit area, and its focus outline still.

```css
.sidebar-toggle__mark {
    transform: translateX(-0.5px);
    transition: transform var(--motion-fast) var(--ease-flick);
}

.sidebar-toggle[aria-expanded="true"] .sidebar-toggle__mark {
    transform: translateX(0.5px);
}
```

The example has a 1px difference between the two end positions. With an output of 3, the mark moves 3px from its start before it returns to the end. The opposite change reverses the direction.

## Example: switch

Use this on the decorative knob of a switch with a 1rem difference between its end positions. This example uses a button with the switch role. For a native checkbox, use its `:checked` state instead.

```css
.switch__knob {
    transform: translateX(0);
    transition: transform var(--motion-enter) var(--ease-overshoot);
}

.switch[aria-checked="true"] .switch__knob {
    transform: translateX(1rem);
}
```

Use the project's switch pattern for its access and interaction rules. Make sure the track permits the peak movement in each direction.

## Tests

1. Check each direction of the transition. The final position must match the real state.
2. Change the state five times in two seconds. Check each reversal for movement outside the available space.
3. Check at each supported screen width and at 200% zoom. The effect does not cause clipping or sideways scroll.
4. Test with a mouse, touch, and keyboard. The effect gives feedback for the same change of state.
5. With reduced motion, each change shows the final state at once.
6. Test the standard curve in the fallback path. The state, focus, and controls work without the overshoot.

## Sources

- [Chris Coyier, Overshooting 1.0 in linear() for Fun and Profit](https://blog.master.dev/overshooting-linear/)
- [MDN, linear() CSS function](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/linear)
