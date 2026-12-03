# Hierarchies in printed reports

**Goal:** a printed or PDF report shows the full scope that it says it shows, at a readable size.

## Rules

1. Use the same data and sibling order as the screen.
2. Give the title, the scope, the date of the data, and any branches that are not shown, with their counts.
3. Open all branches in the scope before export. CSS cannot show rows that were not rendered.
4. Remove buttons, chevrons, hover styles, and animations.
5. Do not export a cropped scroll view. Do not shrink a large diagram until it cannot be read.
6. Add a table of parents and children for each diagram.
7. Check the real output file, not only the browser preview.
8. Do not say a PDF is accessible until you test it.

## Choose the output

| Pattern on screen | In a report |
| --- | --- |
| Tree table | A table with repeated headers, or an outline with indents |
| Miller columns | A snapshot of one path, with each level as a section |
| Nested cards | Nested sections with headings. Split large groups at child boundaries. |
| Node-link, dendrogram, radial tree | A vector diagram when it fits at a readable size. Otherwise, one page for each named subtree, or a table. |
| Organization chart | One page for each division, with the parent's name on each page |
| Treemap | A vector treemap with a legend, the total, and a table of values |

## Print CSS

```css
@media print {
    .tree-row__toggle,
    .tree-view__controls { display: none; }
    thead { display: table-header-group; }
    tr,
    .org-card { break-inside: avoid; }
    :is(h2, h3, h4) { break-after: avoid; }
    [data-entering] { animation: none; }
}
```

## Tests

1. Count the nodes in the report. They match the scope.
2. Page breaks do not split a row or a card. Headers repeat on each page.
3. Text is readable at the printed size, in grayscale.
