# Entrances

**Goal:** new items appear in reading order, in 0.5 seconds or less. The data, the controls, and the focus order are ready at once.

## Choose the entrance

| Content | Effect | Notes |
| --- | --- | --- |
| Cards, list items, board columns | Fade and move from 0.375rem | One entrance for each new batch |
| Labels that show when a sidebar opens | Fade, with an optional 2px blur | Labels only. Icons and hit areas stay still. |
| Table rows | Fade the cells only | Do not move table rows. Movement breaks column alignment and sticky cells. |

## Collection

```css
.enter {
    animation: item-in var(--motion-enter) var(--ease-out)
        min(calc(var(--index, 0) * var(--stagger-step)), var(--stagger-cap)) backwards;
}
.enter:focus-within { animation: none; }

@keyframes item-in {
    from { opacity: 0; translate: 0 var(--motion-travel); }
}
```

1. Set `--index` in reading order, from 0, on each new item: `style="--index: 3"`.
2. Add the class only to the new batch. Do not add it to items that were already on the screen.
3. For a reverse order of N items, use `N - 1 - index`. Do not change the DOM order to change the animation order.
4. For a virtual list, animate only the first batch. Do not animate on each scroll.
5. With a 30ms step and a 180ms cap, item 7 and each item after it starts at 180ms.

## Sidebar labels

```css
.label-enter {
    animation: label-in var(--motion-enter) var(--ease-out)
        min(calc(var(--index, 0) * var(--stagger-step)), var(--stagger-cap)) backwards;
}
.label-enter:focus-within { animation: none; }

@keyframes label-in {
    from { opacity: 0; filter: blur(2px); }
}
```

1. Add the class when the sidebar opens. Remove it when the sidebar closes.
2. Each control keeps its accessible name when the label is not visible. See the `ui-navigation` skill.
3. Do not blur text that the user must read during the effect. Remove the blur if it slows the page.

## Table rows

```css
.table-enter > tr[data-entering] > :is(td, th) {
    animation: cell-in var(--motion-enter) var(--ease-out)
        min(calc(var(--index, 0) * var(--stagger-step)), var(--stagger-cap)) backwards;
}
.table-enter > tr[data-entering]:focus-within > :is(td, th) { animation: none; }

@keyframes cell-in {
    from { opacity: 0; }
}
```

1. Set `--index` on each new `tr`. The cells inherit it.
2. Keep the header, the filters, and the selected-row style still.
3. Do not animate rows on a sort or a page change, unless the project owner asks for it.
4. When fading the cell background harms reading, put the animation on a wrapper in each cell.

## Tests

1. Load a batch of 3 items and a batch of 30. The last item starts by the cap.
2. Sort, filter, and refresh. Existing items do not animate again.
3. Press Tab during an entrance. The focused item shows at once.
4. With reduced motion, all items show at once.
5. Screen reader: the items are read in the same order as they appear.
