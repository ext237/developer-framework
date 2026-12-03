# Step indicator

**Goal:** the user sees how many steps a process has, which steps are done, and which step is current.

Files: [../assets/steps/steps.css](../assets/steps/steps.css), [../assets/steps/steps.html](../assets/steps/steps.html).

## Rules

1. Take each step's state from the process data: complete, current, upcoming, blocked, or skipped.
2. Use an ordered list with a label, such as "Application steps".
3. Set `aria-current="step"` on the current step.
4. Give each state in text. The asset adds hidden text, such as "Completed:", before the step name.
5. Show each state with a shape or symbol too: a check for complete, a ring for current. Do not use color only.
6. Make a step a link only when the user can go to it. Other steps are text.
7. The line between two steps shows if both are complete. It is decoration.
8. Under 40rem, the steps stack in a column.

## Tests

1. Each step's text state matches the data.
2. With a screen reader, the list reads the count, each state, and the current step.
3. In grayscale, complete, current, and upcoming steps look different.
4. At 320 CSS pixels and with long names, the steps stack and do not overlap.
