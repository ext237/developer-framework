# Drag and drop

**Goal:** the user moves or sorts items on one screen by dragging. Each move also works without dragging.

## When to use it

1. Use drag and drop when an item moves to another place on the same screen. Examples: to another list, to a board column, into a group, or to a new position in its list.
2. Do not use drag and drop when the destination is not on the screen. Example: a folder in another view. Use a "Move to" button or menu.
3. The feature's REQ names the items that move and the places that they can go to. It also names the moves that are not allowed. When the REQ does not say, ask the owner.

## Rules

1. Give each drag a way without dragging. For a move, use a "Move to" button or menu. For sorting, use "Move up" and "Move down" buttons, or a position menu. This is WCAG 2.2 success criterion 2.5.7.
2. Make each way without dragging work with the keyboard.
3. Show the item that moves, and a line or a box where the item will go. Mark only the places that accept the item.
4. Escape cancels a drag. The item goes back to its first place.
5. Make the drag work with a mouse, a touch screen, and a pen. The HTML drag and drop API does not work the same on all touch screens. Use pointer events, or a tested library.
6. Ask the owner before you add a drag and drop library.
7. Give the item a drag handle when the item has links, buttons, or text that the user selects.
8. Scroll the list when the user drags an item near the edge of the list.
9. After a move, keep the focus on the moved item. Tell screen reader users the result in a live region. Example: "Fix login moved to In review, position 1 of 2".
10. Save the new place or order. When the server refuses the move, put the item back, and show the reason in text.
11. With reduced motion, move the item without an animation.

## Tests

1. Drag an item with a mouse, and on a touch screen. The item goes to the new place, and the new place is saved.
2. Do each move without dragging, with the keyboard only.
3. With a screen reader, each move is announced.
4. Press Escape during a drag. The item goes back.
5. Drag an item to a place that does not accept it. The item goes back, and the page tells the user why.
6. Drag an item near the edge of a long list. The list scrolls.
7. Turn on reduced motion. The item moves with no animation.
