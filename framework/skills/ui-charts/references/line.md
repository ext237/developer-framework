# Line charts and sparklines

**Goal:** the line shows the real trend over time, with gaps where data is missing, and the trend is also given in text.

## Line chart

1. Compute each point from the data and the scale. Put time on the horizontal axis.
2. Break the line at a missing value. Start a new path segment after the gap. Do not join the points across it.
3. Draw the line as an SVG `path` with `pathLength="100"`. Draw an optional area under it as a separate path.
4. Show axis labels, a legend for each series, and a data table.
5. Do not start the vertical axis at a value other than zero without a clear label. A cut axis makes small changes look large.

```css
.chart__line {
    fill: none;
    stroke: var(--chart-1, #0b57d0);
    stroke-width: 2;
    stroke-linecap: round;
    stroke-linejoin: round;
    stroke-dasharray: 100 100;
}
.chart__line[data-entering] {
    animation: line-draw var(--motion-draw) var(--ease-out) backwards;
}

@keyframes line-draw {
    from { stroke-dashoffset: 100; }
}
.chart__area { fill: color-mix(in srgb, var(--chart-1, #0b57d0) 15%, transparent); }
```

6. The draw follows the path's length, not time. A steep part draws more slowly. To reveal at a steady rate left to right, use a clip rectangle that grows.
7. A dashed series cannot use this draw, because the dash is its style. Fade it in.
8. Draw each series with its own path. Do not animate other series by default.

## Sparkline

A sparkline is a small line in a card, beside a number. It gives the trend only.

1. Show the main value and its period as text, outside the SVG.
2. Give the trend in text, such as "Up 8% from last week". Do not use red and green only.
3. Mark the SVG `aria-hidden="true"` when the text gives the same information.
4. Use the same scale for cards that the user compares.
5. Keep sparklines static by default. Use the line draw only when the project owner asks for it.
6. With fewer than two points, show "Not enough data" in text.

```css
.sparkline {
    display: block;
    inline-size: min(100%, 6rem);
    aspect-ratio: 96 / 28;
}
```

## Tests

1. Each point matches its data value. A missing value makes a gap.
2. The text trend matches the line: up, down, or flat.
3. A data refresh shows the new line at once, with no redraw.
4. Sparklines on cards that the user compares use the same scale.
