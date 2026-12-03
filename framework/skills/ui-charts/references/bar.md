# Bar and progress charts

**Goal:** each bar's length is in proportion to its value on one shared scale, measured from zero.

## Vertical bars in SVG

1. Compute the scale from the data: `y = plotBottom - (value / max) * plotHeight`.
2. Put each bar at its final size. The animation only scales it from the zero line.
3. Use the same scale for each bar in one chart. Show the scale with axis labels or direct value labels.
4. For negative values, put the zero line inside the plot. Grow positive bars up and negative bars down from it.
5. Make the SVG `viewBox` width equal to the drawn width. Then SVG text keeps its CSS size on each screen.

```css
.chart__bar {
    transform-box: fill-box;
    transform-origin: center bottom;
}
.chart__bar--negative { transform-origin: center top; }
.chart[data-entering] .chart__bar {
    animation: bar-grow var(--motion-data) var(--ease-out)
        min(calc(var(--index, 0) * var(--stagger-step)), var(--stagger-cap)) backwards;
}

@keyframes bar-grow {
    from { scale: 1 0; }
}
```

6. Set `--index` on each bar in reading order. Remove `data-entering` after the first entrance.
7. Keep the axes, labels, and the data table still during the entrance.

## Horizontal progress bars

Use these for the progress of one task, or to compare a few rows on one scale, such as a top-ten list.

```html
<li class="progress-row">
    <span class="progress-row__label">North branch</span>
    <span class="progress-row__value">72%</span>
    <span class="progress-row__track" aria-hidden="true">
        <span class="progress-row__fill" data-value="72"></span>
    </span>
</li>
```

```css
.progress-row__track {
    display: block;
    block-size: 0.375rem;
    border-radius: 999px;
    background: var(--color-track, #d0d4da);
    overflow: hidden;
}
.progress-row__fill {
    display: block;
    block-size: 100%;
    inline-size: calc(var(--value, 0) * 1%);
    background: var(--color-accent, #0b57d0);
    transform-origin: left center;
}
.progress-row__fill:dir(rtl) { transform-origin: right center; }
.progress-row__fill[data-entering] {
    animation: fill-grow var(--motion-data) var(--ease-out)
        min(calc(var(--index, 0) * var(--stagger-step)), var(--stagger-cap)) backwards;
}

@keyframes fill-grow {
    from { scale: 0 1; }
}
```

1. Set `--value` from the data. [../assets/chart-template.js](../assets/chart-template.js) copies `data-value` to `--value`.
2. Show the value as text beside each bar.
3. For one task, use `<progress value="72" max="100">` with a visible label. Style it, or hide it visually and keep the custom bar.
4. For a comparison, use one scale for all rows. Do not scale each row to its own maximum.
5. A value of 0 has no fill. A complete task does not move or pulse.

## Tests

1. The longest bar matches the largest value. A value of half the maximum fills half the track.
2. A value of 0 shows no bar. A negative value goes the other way from the zero line.
3. In a right-to-left page, the bars grow from the right.
4. A data refresh does not replay the entrance.
