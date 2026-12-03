# Donut chart

**Goal:** each segment's angle is in proportion to its share of one total, and the legend gives each share in text.

Use a donut for five parts or fewer of one total. For more parts, or to compare sizes, use bars.

## Build it

1. Compute each segment's start and end angle from the data. The total is the sum of the parts.
2. Draw each segment as an SVG `circle` with `pathLength="100"` and a dash: `stroke-dasharray="share 100"`, `stroke-dashoffset="-start"`.
3. Start at 12 o'clock: rotate the SVG by -90 degrees.
4. Show a legend with a color key, the label, the value, and the percentage for each segment.
5. Show the total, or the main share, as text in the middle or beside the chart.
6. When the total is 0, show "No data" in text. Do not draw a full ring.

```html
<svg class="donut" viewBox="0 0 42 42" aria-hidden="true">
    <circle class="donut__track" cx="21" cy="21" r="15.915" />
    <circle class="donut__segment donut__segment--1" cx="21" cy="21" r="15.915"
                    pathLength="100" stroke-dasharray="60 100" stroke-dashoffset="0" />
    <circle class="donut__segment donut__segment--2" cx="21" cy="21" r="15.915"
                    pathLength="100" stroke-dasharray="25 100" stroke-dashoffset="-60" />
</svg>
```

```css
.donut { rotate: -90deg; }
.donut__track,
.donut__segment { fill: none; stroke-width: 6; }
.donut__track { stroke: var(--color-track, #d0d4da); }
.donut__segment--1 { stroke: var(--chart-1, #0b57d0); }
.donut__segment--2 { stroke: var(--chart-2, #8a4b00); }
.donut[data-entering] { animation: donut-in var(--motion-data) var(--ease-out); }

@keyframes donut-in {
    from { opacity: 0; scale: 0.9; }
}
```

## Animation

1. Fade and scale the whole donut in. Do not animate the segment sizes, because the middle frames show wrong shares.
2. A sweep reveal with a conic mask is possible, but it needs `@property` and mask support. Use it only when the project's browsers support both.

## Tests

1. The segment percentages add up to 100%. The legend values match the data.
2. A total of 0 shows the empty state.
3. A very small share is still in the legend, with its value.
4. In grayscale, the legend still identifies each segment.
