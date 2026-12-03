# Gauge

**Goal:** the arc shows where one value is between a minimum and a maximum, and the value is also in text.

Use a gauge for one value in a known range, such as a score or a capacity. For shares of a total, use a donut.

## Build it

1. Know the metric, the unit, the minimum, the maximum, and the value.
2. Convert the value to a percent of the range: `(value - min) / (max - min) * 100`.
3. For a value out of range, show the real value in text, with "Above range" or "Below range". Do not cut it off without a note.
4. Use `<meter>` with `min`, `max`, `low`, `high`, and `optimum` for a measurement. Use `<progress>` for task completion.
5. Draw the arc as two SVG paths with the same shape and `pathLength="100"`: the track, and the fill.

```html
<svg class="gauge" viewBox="0 0 120 70" aria-hidden="true">
    <path class="gauge__track" pathLength="100" d="M 10 60 A 50 50 0 0 1 110 60" />
    <path class="gauge__fill" pathLength="100" d="M 10 60 A 50 50 0 0 1 110 60"
                stroke-dasharray="72 100" />
</svg>
<meter class="visually-hidden" min="0" max="100" value="72">72%</meter>
<p class="gauge__value">72% <span>of capacity</span></p>
```

```css
.gauge__track,
.gauge__fill { fill: none; stroke-width: 8; stroke-linecap: round; }
.gauge__track { stroke: var(--color-track, #d0d4da); }
.gauge__fill { stroke: var(--color-accent, #0b57d0); }
.gauge__fill[data-entering] { animation: gauge-in var(--motion-data) var(--ease-out) backwards; }

@keyframes gauge-in {
    from { stroke-dasharray: 0 100; }
}
.gauge__fill[data-zero] { visibility: hidden; }
```

6. A round line end shows a dot at 0. Set `data-zero` to hide the fill when the value is 0.
7. When the value changes, show the new value at once, or move from the current value. Do not replay from 0.
8. Do not add a count-up to the number unless the project owner asks for it.

## Tests

1. 0, 50, and 100 percent fill none, half, and all of the arc.
2. A value out of range shows its real value and a note.
3. A screen reader reads the value once, with its unit.
