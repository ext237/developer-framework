# Stage board

**Goal:** the user sees work in each stage of a process, with a count for each stage, and can move a record with a keyboard.

## Rules

1. Take the stages, their order, and the allowed moves from the process data.
2. Put each record in the stage that the data gives. Do not move records for appearance.
3. Give each stage a `section` with a heading and a count: "Review (4)".
4. Put the cards in a list. Each card has a heading and the same fields as the others.
5. Show "No items" in an empty stage.
6. Move a record with a button or a menu on the card, such as "Move to Review". Show only the allowed moves.
7. When the feature spec lets the user move records between stages on the board, add drag and drop. Keep the button. See [drag-and-drop.md](drag-and-drop.md).
8. After a move, keep focus on the moved card or on its old stage. Keep the scroll position.
9. When the server refuses a move, put the card back, and show the reason in text.
10. The counts match the board's filter.

## Layout

```css
.stage-board {
    display: grid;
    grid-auto-flow: column;
    grid-auto-columns: minmax(17rem, 1fr);
    gap: var(--space-4);
    overflow-x: auto;
    align-items: start;
}
@media (width < 48rem) {
    .stage-board { grid-auto-flow: row; }
}
```

The board's scroll region needs a label and `tabindex="0"` when it has no focusable content, so keyboard users can scroll it.
New cards can fade in with the collection entrance in the `ui-motion` skill.

## Tests

1. Move a record with only a keyboard. The counts change, and focus stays clear.
2. Make the server refuse a move. The card goes back, and the reason shows.
3. An empty stage shows "No items".
4. At 320 CSS pixels, the stages stack in a column.
