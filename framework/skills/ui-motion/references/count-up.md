# Count-up numbers

**Goal:** a number counts up to its value once, and the real value is always correct and available to screen readers.

## Rules

1. Put the real value in the page as text. A screen reader reads the real value, never the values in between.
2. Show the counting copy with `aria-hidden="true"`. Hide the real text visually with the project's visually-hidden class.
3. Count only on the first show. On an update, show the new value at once.
4. Cancel a count when the value changes or the element is removed.
5. Under reduced motion, show the final value at once.

## Whole numbers with CSS

Use this only for whole numbers of 0 or more, with no grouping or unit.

```css
@property --count {
    syntax: "<integer>";
    inherits: false;
    initial-value: 0;
}
.count {
    --count: var(--target, 0);
    counter-reset: count var(--count);
    font-variant-numeric: tabular-nums;
}
.count::after { content: counter(count); }
.count[data-entering] { animation: count-in var(--motion-data) var(--ease-out); }

@keyframes count-in {
    from { --count: 0; }
}
```

```html
<span class="visually-hidden">1284</span>
<span class="count" data-entering style="--target: 1284" aria-hidden="true"></span>
```

## Formatted numbers with JavaScript

Use `requestAnimationFrame` and `Intl.NumberFormat` for currency, decimals, units, signs, and digit grouping.

```js
/** Counts the visual copy up to the value, then writes the exact final text. */
function countUp(element, value, format, duration = 500) {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) {
        element.textContent = format.format(value);
        return () => {};
    }
    const start = performance.now();
    let frame = 0;
    const step = (now) => {
        const progress = Math.min((now - start) / duration, 1);
        const eased = 1 - (1 - progress) ** 3;
        element.textContent = format.format(value * eased);
        if (progress < 1) frame = requestAnimationFrame(step);
    };
    frame = requestAnimationFrame(step);
    return () => cancelAnimationFrame(frame);
}
```

Call the returned function to cancel the count.

## Tests

1. The final visible number equals the real value, with the correct format.
2. A screen reader reads only the final value.
3. Change the value during a count. The count stops, and the new value shows at once.
4. With reduced motion, the final value shows at once.
