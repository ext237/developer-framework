# Nested cards

**Goal:** each group is a card that holds its children's cards, so the user sees what each group contains.

Use nested cards for few levels, with detail on each item. Card size does not show a value. For sizes, use a treemap.
Use nested cards only when the data has levels. For content with no levels, show the groups with white space and headings. Do not put a card in a card.

## Rules

1. Use a `section` with a heading for each card. The heading levels follow the depth.
2. Put the child cards in a list inside the parent card.
3. Do not make the whole parent card a link when it contains other controls.
4. Use the same padding, border, and gap at each level.
5. After three levels, show a breadcrumb and a "View" link to the deeper branch. Do not flatten the levels without a note.
6. Show "No items" for an empty group, and a count for a closed group.
7. To open and close a card, use `<details>` or a button with `aria-expanded`.

```css
.group-card {
    padding: var(--card-padding);
    border: 1px solid var(--color-border);
    border-radius: var(--radius-md);
}
.group-card__children {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(min(14rem, 100%), 1fr));
    gap: var(--space-3);
    margin: var(--space-3) 0 0;
    padding: 0;
    list-style: none;
}
```

## Tests

1. The heading levels follow the depth, with no skipped level.
2. A group with many children wraps, with no sideways scroll at 320 CSS pixels.
3. Open and close a card with a keyboard. Hidden cards do not get focus.
