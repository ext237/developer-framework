# Organization chart

**Goal:** the chart shows the true reporting lines on one date, with role names that the user can read.

## Rules

1. Say which relationship the chart shows, such as "reports to", and the date of the data.
2. Use only approved data for roles, names, and units. Do not show contact details without approval.
3. Do not show a reporting line from the position of a card. Draw it from the data.
4. For a second manager or a dotted-line manager, show the second line with a different style and a legend. A simple tree cannot show it.
5. Put the role as the main text. Put the name and the unit as the second line.
6. Show vacant, acting, and external roles with text, not only color or a dashed border.
7. Place the root at the top. Put each parent in the middle above its children.
8. Give an outline or a table of the reporting lines, with search for a large organization.

## Small charts with CSS

For two or three levels of fixed-width cards, nested lists with flexbox can draw the lines.
For larger or uneven charts, compute the layout and draw SVG lines, as in [node-link.md](node-link.md).

```css
.org-level { display: flex; justify-content: center; gap: var(--space-4); margin: 0; padding: 0; list-style: none; }
.org-branch { position: relative; display: flex; flex-direction: column; align-items: center; }
.org-branch > .org-level { position: relative; padding-block-start: var(--space-12); }
.org-branch > .org-level::before,
.org-branch > .org-level > .org-branch::before {
    position: absolute;
    inset-inline-start: 50%;
    block-size: var(--space-6);
    border-inline-start: 1.5px solid var(--color-border);
    content: "";
}
.org-branch > .org-level::before { inset-block-start: 0; }
.org-branch > .org-level > .org-branch::before { inset-block-start: calc(-1 * var(--space-6)); }
```

Add a horizontal line across the siblings when a level has two or more children.

## Tests

1. Each reporting line matches the source data.
2. A branch with one child, and a branch with many children, both draw correctly.
3. A vacant role shows "Vacant" in text.
4. The outline gives the same reporting lines as the chart.
5. The chart is readable in grayscale.
