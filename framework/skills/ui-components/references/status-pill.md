# Status pill

**Goal:** a short label shows a record's status in text. Color and a dot only add to the text.

Files: [../assets/status-pill/status-pill.css](../assets/status-pill/status-pill.css), [../assets/status-pill/status-pill.html](../assets/status-pill/status-pill.html).

## Rules

1. Map each status in the data to one type: neutral, info, success, warning, or error. Give unknown values the neutral type.
2. The text says the status, such as "Overdue". Do not show status with color only.
3. The dot is decoration. It has no accessible name.
4. A status pill is not a button. Do not make it focusable. When the status opens a filter, use a separate button or link.
5. Long labels can wrap. Do not cut them off.
6. Do not animate a pill for a state that does not change. Animate the dot only while the state is in progress, such as "Syncing".
7. When the status changes, change the text at once. Do not add a live region to each pill. Announce an important change with a notice, as in [notice.md](notice.md).

## Classes

| Class | Purpose |
| --- | --- |
| `.status` | The pill: inline flex, padding, rounded ends, and the neutral colors |
| `.status--info`, `--success`, `--warning`, `--error` | The type |

## Colors

Text on each background has a contrast of 7:1 or more. Check the contrast again when you change the colors or add a dark theme.

## Tests

1. Each status value in the data maps to a type. An unknown value shows the neutral type.
2. The pills are readable in grayscale and in forced colors.
3. Tab through the page. The pills do not get focus.
4. Only a pill with an in-progress state has an animation.
