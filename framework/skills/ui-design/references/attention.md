# Visual hierarchy and attention

**Goal:** the user sees the most important item first, then the next, in the order the task needs. Strong signals stay rare, so they keep their meaning.

## The signals, from strongest to weakest

| Signal | How it adds importance | Example |
| --- | --- | --- |
| Position | Top and start of the reading direction are seen first. | Page title, then the primary action near it |
| Size | Larger items are seen first. | A 2rem page title above 1rem body text |
| Contrast | A strong difference from the background stands out. | A filled button beside outline buttons |
| Weight | Bold text stands out from regular text. | A bold row label in a table |
| Space | Empty space around an item isolates it. | A summary number with space around it |
| Color | A saturated color stands out from neutral colors. | The accent on the primary button |
| Motion | Movement takes attention from each other signal. | Use only as the `ui-motion` skill permits |

1. Use the fewest signals that make the order clear. Two signals on one item are usually enough.
2. Make each size step 1.2 times or more. A smaller step looks like an error, not a level.
3. Remove emphasis from secondary items before you add emphasis to the main item.

## Actions

| Level | Look | Use for |
| --- | --- | --- |
| Primary | Filled with the accent color | The one main action in an area, such as Save |
| Secondary | Outline, or a neutral fill | Other actions, such as Cancel or Export |
| Quiet | Text only, with an icon or an underline on hover | Low-use actions in a row or a toolbar |
| Danger | Danger color, with a word such as Delete | Actions that destroy data. Ask for confirmation. |

1. Give each area one primary action. A dialog, a form, and a card are each one area.
2. Do not make a destructive action the primary action, unless destruction is the task of the screen.
3. Use the same order for actions on each screen. Put the primary action at the end of the row, or first in a column, in the project's recorded order.

## Color for attention

1. Keep most of the screen neutral. A common starting split is 60% neutral surfaces, 30% secondary color, and 10% accent. It is a heuristic, not a rule.
2. Use the accent for actions, links, focus, and the current selection. Do not use it for decoration.
3. Keep each status color for one meaning. Danger is for errors and destruction, and warning is for risk. Success is for completion, and info is for neutral news.
4. Do not use red for a brand or a decoration. Users read it as an error.
5. Pair each status color with an icon and a word. About 1 man in 12 has a color vision deficiency.
6. Use a badge or a dot for a count or a new item. Remove it when the user opens the item.

## Message levels

Choose the weakest level that the user will notice in time.

| Level | Pattern | Use for | Interrupts |
| --- | --- | --- | --- |
| 1 | Inline text beside the item | A field error, a row status | No |
| 2 | Notice box in the page | A problem with the whole page or form | No |
| 3 | Toast or status message | The result of an action, such as "Saved" | No. It must not hide content or close before the user reads it. |
| 4 | Dialog | A decision that the user must make before they continue | Yes |

1. Announce level 2 and 3 messages with a live region. Use the notice box in the `ui-components` skill.
   The `ui-notifications` skill has the toast, the page banner, and the notification bell.
2. Do not use a dialog to report success.
3. Do not show more than one level 4 message at a time.

## App text hierarchy

An application screen needs fewer text levels than an article.

1. Use three to five levels: page title, section title, body, secondary text, and caption.
2. Show the lower levels with weight and the muted color, not with more sizes.
3. Use the type scale in the `css` skill's `references/typography.md`. Do not add sizes between its steps.
4. Use tabular numbers in tables and changing values: `font-variant-numeric: tabular-nums`.

## Tests

1. Ask a person to name the first three things they see. Compare with the order the task needs.
2. Count the accent-colored items on the screen. More than three in one area dilutes them.
3. Turn off color. Each status still shows by its icon and its word.
4. Count the primary actions in each area. There is one.
